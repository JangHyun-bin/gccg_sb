import { describe, it, expect } from 'vitest';
import { nextChromeState } from '~/lib/scroll-chrome';

describe('scroll-chrome nextChromeState', () => {
  it('최상단 근처(scrollY<24)에선 항상 visible', () => {
    const r = nextChromeState({ prevState: 'hidden', scrollY: 10, dy: 5, acc: 40 });
    expect(r.state).toBe('visible');
    expect(r.acc).toBe(0);
  });

  it('아래로 누적 48px 이상이면 hidden', () => {
    const r = nextChromeState({ prevState: 'visible', scrollY: 100, dy: 50, acc: 0 });
    expect(r.state).toBe('hidden');
    expect(r.acc).toBe(48);
  });

  it('아래로 누적이 48 미만이면 상태 유지', () => {
    const r = nextChromeState({ prevState: 'visible', scrollY: 100, dy: 20, acc: 10 });
    expect(r.state).toBe('visible');
    expect(r.acc).toBe(30);
  });

  it('위로 누적 24px 이상이면 visible', () => {
    const r = nextChromeState({ prevState: 'hidden', scrollY: 500, dy: -30, acc: 0 });
    expect(r.state).toBe('visible');
    expect(r.acc).toBe(-24);
  });

  it('위로 누적이 24 미만이면 상태 유지', () => {
    const r = nextChromeState({ prevState: 'hidden', scrollY: 500, dy: -10, acc: 0 });
    expect(r.state).toBe('hidden');
    expect(r.acc).toBe(-10);
  });

  it('방향 바뀌면 누적치가 상한/하한에서 클램프', () => {
    const down = nextChromeState({ prevState: 'visible', scrollY: 200, dy: 100, acc: 0 });
    expect(down.acc).toBe(48);
    const up = nextChromeState({ prevState: 'hidden', scrollY: 200, dy: -5, acc: 48 });
    expect(up.state).toBe('hidden');
    expect(up.acc).toBe(-5);
  });
});
