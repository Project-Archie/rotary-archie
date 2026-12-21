// Header
export interface HeaderProps {
  /** Primary nav labels, left to right. */
  links?: string[];
  /** Label on the gold call-to-action button. */
  ctaLabel?: string;
  /** Official lockup file from the Brand Center, placed unaltered. Omit to render the reserved zone. */
  logoSrc?: string;
}

export declare function Header(props?: HeaderProps): JSX.Element;

// Hero
export interface HeroProps {
  /** Small azure/gold label above the headline. */
  eyebrow?: string;
  /** Display headline. Accepts line breaks as nodes. */
  headline?: React.ReactNode;
  /** Supporting paragraph beneath the headline. */
  body?: string;
  /** Gold primary button label. */
  primaryLabel?: string;
  /** Outlined secondary button label. */
  secondaryLabel?: string;
}

export declare function Hero(props?: HeroProps): JSX.Element;

// AreasOfFocus
export interface AreaOfFocus {
  /** Area name, rendered as the card heading. */
  name: string;
  /** Lucide icon id shown inside the medallion, a labeled stand-in for the official Brand Center icon, which cannot be altered. */
  icon: string;
  /** The area's official color, as published by the Brand Center. */
  color?: string;
}

export interface AreasOfFocusProps {
  /** Azure label above the section heading. */
  eyebrow?: string;
  /** Section heading. */
  heading?: string;
  /** Intro paragraph beneath the heading. */
  intro?: string;
  /** The areas to render. Defaults to Rotary's seven, in the fixed published order. */
  areas?: AreaOfFocus[];
}

export declare function AreasOfFocus(props?: AreasOfFocusProps): JSX.Element;

// PeopleOfAction
export interface PeopleOfActionProps {
  /** Azure label above the heading. */
  eyebrow?: string;
  /** Section heading. */
  heading?: string;
  /** Pullquote text. Quote marks are added automatically. */
  quote?: string;
  /** Royal Blue button label. */
  ctaLabel?: string;
}

export declare function PeopleOfAction(props?: PeopleOfActionProps): JSX.Element;

// StatsBand
export interface Stat {
  /** The numeral, e.g. "99.9%". */
  n: string;
  /** Supporting sentence beneath the numeral. */
  t: string;
}

export interface StatsBandProps {
  /** Proof points to display. Three reads best. */
  items?: Stat[];
}

export declare function StatsBand(props?: StatsBandProps): JSX.Element;

// Footer
export interface FooterColumn {
  /** Gold column heading. */
  heading: string;
  /** Link labels in the column. */
  items: string[];
}

export interface FooterProps {
  /** Short paragraph beside the logo zone. */
  blurb?: string;
  /** Sitemap columns. */
  columns?: FooterColumn[];
  /** Official lockup file from the Brand Center, placed unaltered. Omit to render the reserved zone. */
  logoSrc?: string;
}

export declare function Footer(props?: FooterProps): JSX.Element;
