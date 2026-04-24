export type ChromeState = 'visible' | 'hidden';

export interface ChromeInput {
  prevState: ChromeState;
  scrollY: number;
  dy: number; // 이번 tick 의 scrollY 변화량 (양수=아래로)
  acc: number; // 누적 치 (양수=아래로 누적, 음수=위로 누적)
}

export interface ChromeResult {
  state: ChromeState;
  acc: number;
}

const HIDE_THRESHOLD = 48;
const SHOW_THRESHOLD = 24;
const TOP_GUARD = 24;

export function nextChromeState(input: ChromeInput): ChromeResult {
  const { prevState, scrollY, dy, acc } = input;

  // 최상단 근처는 무조건 visible, 누적 리셋
  if (scrollY < TOP_GUARD) {
    return { state: 'visible', acc: 0 };
  }

  // 같은 방향이면 누적, 반대 방향이면 리셋
  const sameDirection = (acc >= 0 && dy >= 0) || (acc <= 0 && dy <= 0);
  let newAcc = sameDirection ? acc + dy : dy;

  // 상한/하한 클램프
  if (newAcc > HIDE_THRESHOLD) newAcc = HIDE_THRESHOLD;
  if (newAcc < -SHOW_THRESHOLD) newAcc = -SHOW_THRESHOLD;

  let state: ChromeState = prevState;
  if (newAcc >= HIDE_THRESHOLD) state = 'hidden';
  if (newAcc <= -SHOW_THRESHOLD) state = 'visible';

  return { state, acc: newAcc };
}
