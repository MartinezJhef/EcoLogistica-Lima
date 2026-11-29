/** Bound a request, retaining caller cancellation and never retrying a write. */
export class ConnectionTimeoutError extends Error {
  constructor() { super('El servidor tardó demasiado en responder. Vuelve a intentarlo; tus datos siguen en el formulario.'); this.name='ConnectionTimeoutError'; }
}

export async function withConnectionTimeout<T>(operation: (signal: AbortSignal) => Promise<T>, parent?: AbortSignal | null, timeoutMs = 30000): Promise<T> {
  const controller=new AbortController();
  const cancel=()=>controller.abort();
  if (parent?.aborted) controller.abort();
  else parent?.addEventListener('abort',cancel,{once:true});
  let timedOut=false;
  const timer=setTimeout(()=>{timedOut=true;controller.abort();},timeoutMs);
  try { return await operation(controller.signal); }
  catch(error) { if(timedOut) throw new ConnectionTimeoutError(); throw error; }
  finally { clearTimeout(timer);parent?.removeEventListener('abort',cancel); }
}

export function fetchWithTimeout(url: string, options: RequestInit = {}, timeoutMs = 30000): Promise<Response> {
  return withConnectionTimeout(signal=>fetch(url,{...options,signal}),options.signal,timeoutMs);
}
