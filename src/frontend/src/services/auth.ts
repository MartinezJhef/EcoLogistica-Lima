import { Usuario, RolUsuario } from './api';
import { fetchWithTimeout, withConnectionTimeout } from './connection';

const STORAGE_KEY = 'ecologistica_auth_user';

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
      if(typeof result?.access_token!=='string' || !result.access_token || !result.usuario?.usuario_id ||
        !['ADMIN','OFICINA','REPARTIDOR','CLIENTE'].includes(result.usuario?.rol) || !Array.isArray(result.usuario?.permisos)) {
        throw new Error('El servidor devolvió una sesión incompleta. Vuelve a intentarlo.');
      }
      return result;
    });
    localStorage.setItem('ecologistica_access_token', result.access_token);
    AuthService.setUser(result.usuario);
    return result.usuario;
  },

  /**
   * Inicio rápido por rol para demostración
   */
  loginAsRole: async (rol: RolUsuario): Promise<Usuario> => {
    throw new Error('Introduce el correo y la contraseña de tu cuenta para iniciar sesión.');
  },
};
