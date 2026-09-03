import hairTopperLeft1Img from '@/assets/images/sections/hair-topper/left-1.jpg'
import hairTopperLeft2Img from '@/assets/images/sections/hair-topper/left-2.png'
import hairTopperLeft3Img from '@/assets/images/sections/hair-topper/left-3.png'
import hairTopperRightImg from '@/assets/images/sections/hair-topper/right.png'
import colorMixedImg from '@/assets/images/sections/section-color-mixed.jpg'
import colorOmbreImg from '@/assets/images/sections/section-color-ombre.jpg'
import colorPianoImg from '@/assets/images/sections/section-color-piano.jpg'
import hairColorsChartImg from '@/assets/images/sections/section-hair-colors-chart.jpg'
import hairLengthImg from '@/assets/images/sections/section-hair-length.jpg'
import hairMaterialImg from '@/assets/images/sections/section-hair-material.jpg'
import hairRatioImg from '@/assets/images/sections/section-hair-ratio.png'
import hairTexturesImg from '@/assets/images/sections/section-hair-textures.jpg'
import packagingImg from '@/assets/images/sections/section-packaging.jpg'
import priceQuoteImg from '@/assets/images/sections/section-price-quote.jpg'

export const HAIR_TOPPER_THUMBS = [
  { src: hairTopperLeft1Img, alt: 'Hair topper base types and sizes', label: 'Base types' },
  { src: hairTopperLeft2Img, alt: 'Hair topper color samples on display', label: 'Color samples' },
  { src: hairTopperLeft3Img, alt: 'Hair topper collection in stock colors', label: 'Stock colors' },
] as const

export const SECTION_IMAGES = {
  hairTopperMain: hairTopperRightImg,
  hairMaterial: hairMaterialImg,
  hairColorsChart: hairColorsChartImg,
  hairRatio: hairRatioImg,
  hairTextures: hairTexturesImg,
  hairLength: hairLengthImg,
  packaging: packagingImg,
  priceQuote: priceQuoteImg,
  colorPiano: colorPianoImg,
  colorOmbre: colorOmbreImg,
  colorMixed: colorMixedImg,
} as const

export const COLOR_THUMBS = [
  { src: colorPianoImg, label: 'Piano highlights', alt: 'Piano highlight hair color' },
  { src: colorOmbreImg, label: 'Ombre gradients', alt: 'Ombre gradient hair color' },
  { src: colorMixedImg, label: 'Custom blends', alt: 'Mixed custom hair color blend' },
] as const
