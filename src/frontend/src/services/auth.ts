import { Usuario, RolUsuario } from './api';
import { fetchWithTimeout, withConnectionTimeout } from './connection';

const STORAGE_KEY = 'ecologistica_auth_user';

function saveAuthenticatedSession(result:any):Usuario {
  if(typeof result?.access_token!=='string' || !result.access_token || !result.usuario?.usuario_id ||
    !['ADMIN','OFICINA','REPARTIDOR','CLIENTE'].includes(result.usuario?.rol) || !Array.isArray(result.usuario?.permisos)) {
    throw new Error('El servidor devolvió una sesión incompleta. Vuelve a intentarlo.');
  }
  localStorage.setItem('ecologistica_access_token',result.access_token);
  localStorage.setItem(STORAGE_KEY,JSON.stringify(result.usuario));
  return result.usuario;
}

export const AuthService = {
  /**
   * Obtiene el usuario activo guardado en la sesión local
   */
  getUser: (): Usuario | null => {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return null;
      return JSON.parse(raw) as Usuario;
    } catch {
      return null;
    }
  },

  /**
   * Guarda el usuario en almacenamiento local
   */
  setUser: (usuario: Usuario): void => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(usuario));
  },

  /**
   * Cierra la sesión activa
   */
  logout: (): void => {
    localStorage.removeItem(STORAGE_KEY);
    localStorage.removeItem('ecologistica_access_token');
  },

  /**
   * Prueba la salud y latencia del backend configurado.
   */
  pingSupabase: async (): Promise<{ ok: boolean; latencyMs: number }> => {
    const start = performance.now();
    try {
      const response = await fetchWithTimeout(`${import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'}/health`);
      const end = performance.now();
      return { ok: response.ok, latencyMs: Math.round(end - start) };
    } catch {
      return { ok: false, latencyMs: 0 };
    }
  },

  /**
   * Autenticación exclusiva contra el servidor, sin reintentos automáticos.
   */
  login: async (email: string, password?: string): Promise<Usuario> => {
    const result = await withConnectionTimeout(async signal => {
      let response: Response;
      try {
        response = await fetch(`${import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'}/auth/login`, {
          method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({email: email.trim().toLowerCase(), password: password || ''}), signal
        });
      } catch {
        throw new Error('No se pudo conectar con el servidor. Comprueba la conexión y vuelve a intentarlo.');
      }
      if (!response.ok) {
        if(response.status===401 || response.status===403) throw new Error('Credenciales inválidas. Revisa tu correo y contraseña.');
        if(response.status===429) throw new Error('Demasiados intentos. Espera unos minutos antes de volver a iniciar sesión.');
        throw new Error('El servidor no está disponible en este momento. Vuelve a intentarlo.');
      }
      let result;
      try { result=await response.json(); } catch { throw new Error('El servidor devolvió una respuesta inválida. Vuelve a intentarlo.'); }
      return result;
    });
    return saveAuthenticatedSession(result);
  },

  extendSession: async ():Promise<Usuario> => {
    const token=localStorage.getItem('ecologistica_access_token');
    if(!token)throw new Error('La sesión terminó. Vuelve a identificarte.');
    const result=await withConnectionTimeout(async signal=>{
      const response=await fetch(`${import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'}/auth/renovar`,{
        method:'POST',headers:{Authorization:`Bearer ${token}`},signal
      });
      if(response.status===401){
        AuthService.logout();window.dispatchEvent(new Event('ecologistica-session-expired'));
        throw new Error('La sesión terminó. Vuelve a identificarte.');
      }
      if(!response.ok)throw new Error('No se pudo extender la sesión. Vuelve a intentarlo antes de que termine.');
      return await response.json();
    });
    return saveAuthenticatedSession(result);
  },

  /**
   * Inicio rápido por rol para demostración
   */
  loginAsRole: async (rol: RolUsuario): Promise<Usuario> => {
    throw new Error('Introduce el correo y la contraseña de tu cuenta para iniciar sesión.');
  },
};
