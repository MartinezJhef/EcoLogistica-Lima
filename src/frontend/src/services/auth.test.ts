import { describe, it, expect, beforeEach, afterEach, vi } from 'vitest';
import { AuthService } from './auth';
import { CUENTAS_PREDEFINIDAS } from '../test/demoFixtures';
import { Usuario } from './api';

describe('Servicio de Autenticación: AuthService', () => {
  afterEach(()=>vi.useRealTimers());
  beforeEach(() => {
    localStorage.clear();
    vi.restoreAllMocks();
  });

  it('getUser retorna null cuando no existe sesión en localStorage', () => {
    const user = AuthService.getUser();
    expect(user).toBeNull();
  });

  it('setUser guarda el usuario en localStorage y getUser lo recupera correctamente', () => {
    const mockUser: Usuario = CUENTAS_PREDEFINIDAS[0];
    AuthService.setUser(mockUser);

    const retrieved = AuthService.getUser();
    expect(retrieved).not.toBeNull();
    expect(retrieved?.email).toBe('admin@example.test');
    expect(retrieved?.rol).toBe('ADMIN');
  });

  it('logout elimina la sesión del localStorage', () => {
    AuthService.setUser(CUENTAS_PREDEFINIDAS[1]);
    expect(AuthService.getUser()).not.toBeNull();

    AuthService.logout();
    expect(AuthService.getUser()).toBeNull();
  });

  it('comprueba contraseña en el servidor y guarda el token recibido', async () => {
    const user = CUENTAS_PREDEFINIDAS[0];
    globalThis.fetch = vi.fn().mockResolvedValue({ok:true, json:async()=>({access_token:'signed-token', usuario:user})});
    expect(await AuthService.login(user.email, 'contraseña')).toEqual(user);
    expect(localStorage.getItem('ecologistica_access_token')).toBe('signed-token');
    expect(JSON.parse((globalThis.fetch as any).mock.calls[0][1].body).password).toBe('contraseña');
  });
  it('no crea perfiles ni acepta cuentas predefinidas cuando el servidor falla', async () => {
    globalThis.fetch = vi.fn().mockRejectedValue(new Error('Sin conexión'));
    await expect(AuthService.login('admin@example.test', 'incorrecta')).rejects.toThrow();
    expect(AuthService.getUser()).toBeNull();
  });
  it('rechaza credenciales inválidas y acceso por selección de rol', async () => {
    globalThis.fetch = vi.fn().mockResolvedValue({ok:false});
    await expect(AuthService.login('no@existe.pe','incorrecta')).rejects.toThrow();
    await expect(AuthService.loginAsRole('ADMIN')).rejects.toThrow();
    expect(AuthService.getUser()).toBeNull();
  });

  it.each([[401,'Credenciales inválidas'],[429,'Demasiados intentos'],[503,'El servidor no está disponible']])('distingue HTTP %s sin guardar una sesión ni repetir credenciales',async(status,message)=>{
    const fetch=vi.fn().mockResolvedValue({ok:false,status});globalThis.fetch=fetch;
    await expect(AuthService.login('audit@example.test','no-publicar')).rejects.toThrow(String(message));
    expect(fetch).toHaveBeenCalledTimes(1);
    expect(localStorage.getItem('ecologistica_access_token')).toBeNull();expect(AuthService.getUser()).toBeNull();
  });
  it('rechaza una respuesta HTTP 200 incompleta sin guardar un token inválido',async()=>{
    globalThis.fetch=vi.fn().mockResolvedValue({ok:true,json:async()=>({access_token:'unexpected',usuario:{rol:'ADMIN'}})});
    await expect(AuthService.login('audit@example.test','no-publicar')).rejects.toThrow('sesión incompleta');
    expect(localStorage.getItem('ecologistica_access_token')).toBeNull();expect(AuthService.getUser()).toBeNull();
  });
  it('extends an active session explicitly using only its bearer token',async()=>{
    const user=CUENTAS_PREDEFINIDAS[0];localStorage.setItem('ecologistica_access_token','valid-old-token');
    const fetch=vi.fn().mockResolvedValue({ok:true,status:200,json:async()=>({access_token:'renewed-token',usuario:user})});globalThis.fetch=fetch;
    expect(await AuthService.extendSession()).toEqual(user);
    expect(fetch).toHaveBeenCalledTimes(1);expect(fetch.mock.calls[0][1].headers.Authorization).toBe('Bearer valid-old-token');
    expect(fetch.mock.calls[0][1].body).toBeUndefined();expect(localStorage.getItem('ecologistica_access_token')).toBe('renewed-token');
  });
  it('does not extend missing or rejected sessions and clears a rejected token',async()=>{
    globalThis.fetch=vi.fn();await expect(AuthService.extendSession()).rejects.toThrow('sesión terminó');expect(fetch).not.toHaveBeenCalled();
    AuthService.setUser(CUENTAS_PREDEFINIDAS[0]);localStorage.setItem('ecologistica_access_token','expired-token');
    vi.mocked(fetch).mockResolvedValue({status:401,ok:false} as Response);
    await expect(AuthService.extendSession()).rejects.toThrow('sesión terminó');expect(AuthService.getUser()).toBeNull();
    expect(localStorage.getItem('ecologistica_access_token')).toBeNull();
  });
  it('también limita la espera si el servidor envía cabeceras pero deja el cuerpo pendiente',async()=>{
    vi.useFakeTimers();
    globalThis.fetch=vi.fn().mockImplementation((_url,options)=>Promise.resolve({ok:true,json:()=>new Promise((_resolve,reject)=>{
      options.signal.addEventListener('abort',()=>reject(new DOMException('Aborted','AbortError')),{once:true});
    })}));
    const pending=AuthService.login('audit@example.test','no-publicar');
    const rejected=expect(pending).rejects.toThrow('tardó demasiado');
    await vi.advanceTimersByTimeAsync(30000);await rejected;
    expect(localStorage.getItem('ecologistica_access_token')).toBeNull();expect(vi.getTimerCount()).toBe(0);
  });

  it('pingSupabase mide latencia o maneja desconexión', async () => {
    // Caso 1: Supabase responde OK
    globalThis.fetch = vi.fn().mockResolvedValue({ ok: true, status: 200 } as Response);
    const pingOk = await AuthService.pingSupabase();
    expect(pingOk.ok).toBe(true);

    // Caso 2: Supabase no disponible
    globalThis.fetch = vi.fn().mockRejectedValue(new Error('Network error'));
    const pingFail = await AuthService.pingSupabase();
    expect(pingFail.ok).toBe(false);
  });
});

