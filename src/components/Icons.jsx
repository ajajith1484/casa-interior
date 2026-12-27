const P = {
  turn: <><path d="m15 14 5-5-5-5" /><path d="M4 20v-7a4 4 0 0 1 4-4h12" /></>,
  up: <><path d="M7 7h10v10" /><path d="M7 17 17 7" /></>,
  eye: <><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z" /><circle cx="12" cy="12" r="3" /></>,
  layers: <><path d="m12 3 9 5-9 5-9-5 9-5Z" /><path d="m3 13 9 5 9-5" /></>,
  home: <><path d="m3 11 9-8 9 8" /><path d="M5 9.5V21h14V9.5" /><path d="M10 21v-7h4v7" /></>,
};
export const Icon = ({ name, size = 18, width = 1.6 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{P[name]}</svg>
);
export const Stars = () => (
  <div className="stars" aria-label="Five stars">
    {[0, 1, 2, 3, 4].map((i) => <svg key={i} width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3 7 7.5.6-5.700 4.900 1.800 7.400L12 18l-6.600 3.900 1.800-7.400L1.500 9.600 9 9Z" /></svg>)}
  </div>
);
