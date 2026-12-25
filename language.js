const lang = typeof document === 'undefined' ? 'ko' : document.documentElement.lang;
export const english = lang === 'en';
export const spanish = lang === 'es';
export const t = (ko, en, es) => spanish ? es : english ? en : ko;
