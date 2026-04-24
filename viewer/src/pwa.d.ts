declare module 'virtual:pwa-register' {
  export interface RegisterSWOptions {
    immediate?: boolean;
    onNeedRefresh?: () => void;
    onOfflineReady?: () => void;
    onRegistered?: (r: ServiceWorkerRegistration | undefined) => void;
    onRegisterError?: (e: unknown) => void;
  }
  export function registerSW(opts?: RegisterSWOptions): (reloadPage?: boolean) => Promise<void>;
}
