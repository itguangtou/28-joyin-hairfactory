import americanexpressIcon from '@/assets/icons/americanexpress.svg'
import applepayIcon from '@/assets/icons/applepay.svg'
import chaseIcon from '@/assets/icons/chase.svg'
import citibankIcon from '@/assets/icons/citibank.svg'
import clickHereGif from '@/assets/icons/click-here.gif'
import dhlIcon from '@/assets/icons/dhl.svg'
import facebookIcon from '@/assets/icons/facebook.svg'
import fedexIcon from '@/assets/icons/fedex.svg'
import googlepayIcon from '@/assets/icons/googlepay.svg'
import instagramIcon from '@/assets/icons/instagram.svg'
import mastercardIcon from '@/assets/icons/mastercard.svg'
import paypalIcon from '@/assets/icons/paypal.svg'
import qrInstagram from '@/assets/icons/qr-instagram.png'
import qrWechat from '@/assets/icons/qr-wechat.jpg'
import qrWhatsapp from '@/assets/icons/qr-whatsapp.jpg'
import threadsIcon from '@/assets/icons/threads.png'
import visaIcon from '@/assets/icons/visa.svg'
import westernunionIcon from '@/assets/icons/westernunion.svg'
import socialGridImg from '@/assets/images/sections/section-social-grid.jpg'

export const PAYMENT_ICONS = [
  { src: visaIcon, alt: 'Visa' },
  { src: mastercardIcon, alt: 'Mastercard' },
  { src: americanexpressIcon, alt: 'American Express' },
  { src: paypalIcon, alt: 'PayPal' },
  { src: applepayIcon, alt: 'Apple Pay' },
  { src: googlepayIcon, alt: 'Google Pay' },
  { src: westernunionIcon, alt: 'Western Union' },
  { src: chaseIcon, alt: 'Chase' },
  { src: citibankIcon, alt: 'Citibank' },
  { src: dhlIcon, alt: 'DHL' },
  { src: fedexIcon, alt: 'FedEx' },
] as const

export const SOCIAL_URLS = {
  facebook: 'https://www.facebook.com/profile.php?id=61594922411423&sk=reels_tab',
  instagram: 'https://www.instagram.com/eason17661377189/',
} as const

export const SOCIAL_LINKS = [
  { href: SOCIAL_URLS.instagram, icon: instagramIcon, alt: 'Instagram', label: 'Instagram' },
  { href: SOCIAL_URLS.facebook, icon: facebookIcon, alt: 'Facebook', label: 'Facebook' },
  { href: '#', icon: threadsIcon, alt: 'Threads', label: 'Threads' },
] as const

export const CONTACT_QR_CODES = [
  { href: SOCIAL_URLS.instagram, src: qrInstagram, alt: 'Instagram QR code', label: 'Instagram' },
  { href: 'https://wa.me/8617661377189', src: qrWhatsapp, alt: 'WhatsApp QR code', label: 'WhatsApp' },
  { href: '#', src: qrWechat, alt: 'WeChat QR code', label: 'WeChat' },
] as const

export const SOCIAL_ASSETS = {
  clickHere: clickHereGif,
  grid: socialGridImg,
} as const
