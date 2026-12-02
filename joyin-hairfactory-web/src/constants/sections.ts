export interface SectionParagraph {
  text: string
  bold?: boolean
}

export interface SplitSection {
  id: string
  title: string
  titleCentered?: boolean
  imageAlt: string
  imagePosition: 'left' | 'right'
  paragraphs: SectionParagraph[]
  checklist?: string[]
}

export interface ColorThumb {
  src: string
  label: string
  alt: string
}

export const HAIR_TOPPER_SECTION = {
  title: 'Hair Topper',
  mainAlt: 'Hair topper color chart',
  paragraphs: [
    'Our premium hair toppers are crafted from top-grade European human hair. With proper daily care, they can last for more than 3 years.',
    'We offer multiple base options in different sizes:',
    '3×5 Mono (51g/pc),',
    '5×5 Mono (70g/pc),',
    '5.5×6.5 Mono (91g/pc),',
    '3×5 Silk (51g/pc),',
    '6×5.5 Swiss Lace (91g/pc).',
    'Density: 130%+.',
    'Ready-to-ship stock lengths are 14-inch and 16-inch.',
  ],
} as const

export const HAIR_MATERIAL_SECTION: SplitSection = {
  id: 'hair-material',
  title: 'Hair material we use',
  imageAlt: 'Microscopic view of premium human hair cuticle',
  imagePosition: 'right',
  paragraphs: [
    {
      text: 'Joy in sources verified 100% human hair only — never mixed with synthetic fiber or animal hair.',
      bold: true,
    },
    {
      text: 'Our Remy bundles are single-donor with cuticles aligned in one direction, which keeps extensions smooth, glossy, and resistant to tangling during daily wear.',
    },
    {
      text: 'Each batch passes visual inspection and hand-feel testing before production, so your salon receives consistent quality from order to order.',
    },
    {
      text: 'With proper care, Joy in extensions typically last 12–36 months — premium material costs a little more, but it saves rework and client complaints.',
    },
  ],
}

export const HAIR_COLORS_COPY = {
  title: 'Hair Colors',
  chartAlt: 'Joy in hair color inventory chart',
  items: [
    'Our stock includes 70+ ready shades, from deep naturals (#1–#8) to popular salon blondes and fashion tones.',
    'Need a signature blend? We can stripe, mix, or match swatches from your sample or photo reference.',
    'Ombre, root shadow, and piano highlights are available from small trial quantities for your market test.',
  ],
}

export const HAIR_RATIO_SECTION: SplitSection = {
  id: 'hair-ratio',
  title: 'Hair Ratio System',
  imageAlt: 'Joy in hair ratio thickness comparison',
  imagePosition: 'left',
  paragraphs: [
    {
      text: 'Choose the density that fits your price point and client expectation.',
      bold: true,
    },
    {
      text: 'Single drawn hair offers a natural taper for everyday volume. Double drawn adds fullness through the mid-lengths and ends.',
    },
    {
      text: 'Super double (triple) drawn delivers the thickest tips — ideal for premium installs and full-glam transformations.',
    },
    {
      text: 'Tell us your target market and we will recommend the best ratio for tape, tip, or weft orders.',
    },
  ],
}

export const HAIR_TEXTURES_SECTION = {
  title: 'Hair Textures we make',
  imageAlt: 'Joy in hair texture collection',
  textures: [
    '1. Straight (ST)',
    '2. Kinky Straight (KKS)',
    '3. Body Wave (BW)',
    '4. Natural Wave (NW)',
    '5. Water Wave (WW)',
    '6. Deep Wave (DW)',
    '7. Deep Curly (DC)',
    '8. Kinky Curly (KC)',
    '9. Loose Curly (LC)',
    '10. Loose Wave (LW)',
  ],
  note: 'All textures can be customized in length, ratio, and color to match your salon menu.',
}

export const HAIR_LENGTH_SECTION = {
  title: 'Hair length available',
  imageAlt: 'Joy in hair length measurement guide',
  intro:
    'Standard measurement is in inches from top to tip. Use the chart below for quick cm conversion when briefing your team.',
  table: [
    ['14 in', '35 cm'],
    ['16 in', '40 cm'],
    ['18 in', '45 cm'],
    ['20 in', '50 cm'],
    ['22 in', '55 cm'],
    ['24 in', '60 cm'],
    ['26 in', '65 cm'],
    ['28 in', '70 cm'],
    ['30 in', '75 cm'],
  ],
}

export const PACKAGING_SECTION: SplitSection = {
  id: 'packaging',
  title: 'Customized Packages with your logo and brand name from small quantity',
  titleCentered: true,
  imageAlt: 'Joy in custom branded hair packaging',
  imagePosition: 'right',
  paragraphs: [
    {
      text: 'Build your own brand from day one — even on your first sample order.',
      bold: true,
    },
    {
      text: 'Bulk orders can use offset printing through our partner facility for boxes, sleeves, and hang tags.',
    },
    {
      text: 'For small runs, we print full-color labels in-house and apply them to your pouches, cards, or cartons.',
    },
    {
      text: 'Send your logo file and size preference, and we will prepare a mockup before production starts.',
    },
  ],
}

export const PAYMENT_SECTION = {
  title: 'Payment & Shipping',
  columns: [
    'For orders under USD 1,000, Joy in supports PayPal invoicing. We email a secure payment link so you can pay by PayPal balance, card, or Apple Pay with full transaction records.',
    'For wholesale orders, bank transfer is available with a 30% deposit and balance before shipment. Corporate accounts can be arranged through major international banking partners.',
    'Shipments go out via DHL or FedEx on negotiated partner rates. Most USA, Canada, UK, EU, and Oceania destinations typically arrive within 3–5 business days after dispatch.',
  ],
}

export const PRICE_LIST_SECTION: SplitSection = {
  id: 'price-list',
  title: 'Price List',
  imageAlt: 'Joy in custom quotation process',
  imagePosition: 'left',
  paragraphs: [
    {
      text: 'Every Joy in quote is built to your specification — we do not publish one fixed public price sheet.',
      bold: true,
    },
    {
      text: 'Share the following details and our team will return a tailored offer within one business day:',
    },
  ],
  checklist: [
    'Product type (tape, tip, weft, clip-in, etc.)',
    'Main lengths and approximate monthly volume',
    'Preferred colors: single, blend, ombre, or custom',
    'Texture profile: straight, wave, or curly',
    'Destination country and preferred currency',
    'Shipping address or nearest port for freight quotes',
  ],
}

export const SOCIAL_SECTION = {
  title: 'To watch what we do every day',
  body: 'Follow Joy in on Facebook, Instagram, and Threads for daily clips of sorting, coloring, QC, and new product drops. See how we work before you place your first wholesale order.',
  extra: 'New followers occasionally receive a one-time shipping discount on their first sample shipment.',
  cta: 'please click to watch...',
}

export const CONTACT_SECTION = {
  title: 'Contact Us',
  lines: [
    'Trade Office: Qingdao, Shandong, China',
    'Factory Address: No.29 Donghuan Rd, Juancheng, Heze, Shandong, China',
    'Email: service@joyinhairfactory.com',
    'TEL / WHATSAPP / SMS: +86 176 6137 7189',
  ],
  qrHint: 'Scan or tap your preferred channel to reach our sales team:',
}
