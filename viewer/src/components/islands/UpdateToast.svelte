<script lang="ts">
  import { onMount } from 'svelte';
  import { RefreshCw } from '@lucide/svelte';

  let show = $state(false);
  let force = $state(false);
  let updateSW: ((reloadPage?: boolean) => Promise<void>) | null = null;

  onMount(async () => {
    if (!('serviceWorker' in navigator)) return;

    try {
      const mod = await import('virtual:pwa-register');
      updateSW = mod.registerSW({
        onNeedRefresh() { show = true; },
        onOfflineReady() {
          // 첫 방문 시 오프라인 준비 완료. 조용히 성공 — 별도 토스트 안 띄움.
        },
      });
    } catch (e) {
      // dev 모드 또는 SW 미지원 환경 — 조용히 무시
      console.debug('PWA register unavailable:', e);
    }

    // 마지막으로 사용자가 본 업데이트 시점에서 7일 경과 시 강제 모드
    try {
      const lastSeenRaw = localStorage.getItem('gccg:last-update-seen');
      const lastSeen = lastSeenRaw ? parseInt(lastSeenRaw, 10) : Date.now();
      if (!lastSeenRaw) {
        localStorage.setItem('gccg:last-update-seen', String(Date.now()));
      } else if (Date.now() - lastSeen > 7 * 24 * 60 * 60 * 1000) {
        // 7일 경과했으면 다음 필요 새 버전 알림이 뜰 때 강제 모드
        force = true;
      }
    } catch {}
  });

  async function refresh() {
    try {
      localStorage.setItem('gccg:last-update-seen', String(Date.now()));
    } catch {}
    if (updateSW) {
      await updateSW(true);
    } else {
      location.reload();
    }
  }

  function dismiss() {
    if (force) return;
    try {
      localStorage.setItem('gccg:last-update-seen', String(Date.now()));
    } catch {}
    show = false;
  }
</script>

{#if show}
  <div class="toast" class:toast--force={force} role="status" aria-live="polite">
    <span style="display:inline-flex;align-items:center;gap:6px"><RefreshCw size={16} strokeWidth={2} /> 새 버전이 있습니다{force ? ' (업데이트 필요)' : ''}.</span>
    <div class="toast__actions">
      <button onclick={refresh}>새로고침</button>
      {#if !force}<button class="toast__dismiss" onclick={dismiss}>나중에</button>{/if}
    </div>
  </div>
{/if}

<style>
  .toast {
    position: fixed;
    bottom: 16px;
    left: 50%;
    transform: translateX(-50%);
    background: var(--color-toast-bg, #0f172a);
    color: var(--color-toast-fg, #ffffff);
    padding: 12px 16px;
    border-radius: 8px;
    z-index: 200;
    display: flex;
    gap: 12px;
    align-items: center;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    font-size: 13px;
    max-width: 90vw;
  }
  .toast--force { background: #dc2626; color: #ffffff; }
  .toast__actions { display: flex; gap: 8px; }
  .toast button {
    background: rgba(255, 255, 255, 0.15);
    color: inherit;
    border: none;
    padding: 4px 12px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    font-family: inherit;
  }
  .toast button:hover { background: rgba(255, 255, 255, 0.25); }
  .toast__dismiss { background: transparent; }
</style>
