export type ChromeState = 'visible' | 'hidden';

export interface ChromeInput {
  prevState: ChromeState;
  scrollY: number;
  dy: number;
  acc: number;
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

  if (scrollY < TOP_GUARD) {
    return { state: 'visible', acc: 0 };
  }

  const sameDirection = (acc >= 0 && dy >= 0) || (acc <= 0 && dy <= 0);
  let newAcc = sameDirection ? acc + dy : dy;

  if (newAcc > HIDE_THRESHOLD) newAcc = HIDE_THRESHOLD;
  if (newAcc < -SHOW_THRESHOLD) newAcc = -SHOW_THRESHOLD;

  let state: ChromeState = prevState;
  if (newAcc >= HIDE_THRESHOLD) state = 'hidden';
  if (newAcc <= -SHOW_THRESHOLD) state = 'visible';

  return { state, acc: newAcc };
}
