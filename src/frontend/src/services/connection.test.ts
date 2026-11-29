import {afterEach,describe,expect,it,vi} from 'vitest';
import {fetchWithTimeout,ConnectionTimeoutError} from './connection';

afterEach(()=>{vi.useRealTimers();vi.restoreAllMocks();});
function stalledFetch() {
  return vi.spyOn(globalThis,'fetch').mockImplementation((_url,options)=>new Promise((_resolve,reject)=>{
    const signal=options?.signal;
    const fail=()=>reject(new DOMException('Aborted','AbortError'));
    if(signal?.aborted)fail();else signal?.addEventListener('abort',fail,{once:true});
  }));
}
describe('Bounded requests',()=>{
  it('aborts a stalled request and sends it only once',async()=>{
    vi.useFakeTimers();const fetch=stalledFetch();
    const pending=fetchWithTimeout('/health',{},30000);
    const rejected=expect(pending).rejects.toBeInstanceOf(ConnectionTimeoutError);
    await vi.advanceTimersByTimeAsync(30000);await rejected;
    expect(fetch).toHaveBeenCalledTimes(1);expect(vi.getTimerCount()).toBe(0);
  });
  it('clears the timeout after a successful response',async()=>{
    vi.useFakeTimers();vi.spyOn(globalThis,'fetch').mockResolvedValue({ok:true} as Response);
    await fetchWithTimeout('/health');expect(vi.getTimerCount()).toBe(0);
  });
  it('keeps caller cancellation distinct from a timeout',async()=>{
    stalledFetch();const caller=new AbortController();
    const pending=fetchWithTimeout('/health',{signal:caller.signal});
    const rejected=expect(pending).rejects.toMatchObject({name:'AbortError'});
    caller.abort();await rejected;
  });
  it('does not restart an already cancelled request',async()=>{
    stalledFetch();const caller=new AbortController();caller.abort();
    await expect(fetchWithTimeout('/health',{signal:caller.signal})).rejects.toMatchObject({name:'AbortError'});
  });
});
