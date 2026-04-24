<script lang="ts">
  import { onMount } from 'svelte';
  import { nextChromeState, type ChromeState } from '~/lib/scroll-chrome';

  onMount(() => {
    let lastY = window.scrollY;
    let acc = 0;
    let state: ChromeState = 'visible';
    let ticking = false;

    // 초기값 설정
    document.body.dataset.chrome = 'visible';

    function handle() {
      const y = window.scrollY;
      const dy = y - lastY;
      lastY = y;

      // 시트/모달 열려있으면 잠금
      if (document.body.dataset.chromeLock === '1') {
        ticking = false;
        return;
      }

      const r = nextChromeState({ prevState: state, scrollY: y, dy, acc });
      acc = r.acc;

      if (r.state !== state) {
        state = r.state;
        document.body.dataset.chrome = state;
      }
      ticking = false;
    }

    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(handle);
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  });
</script>
