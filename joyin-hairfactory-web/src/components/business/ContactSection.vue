<script setup lang="ts">
import contactMapImg from '@/assets/images/contact-map.png'
import BrandTitle from '@/components/business/BrandTitle.vue'
import { CONTACT_QR_CODES } from '@/constants/brand-icons'
import { CONTACT_SECTION } from '@/constants/sections'
import { SITE_NAME } from '@/constants/site'
</script>

<template>
  <section class="home-section home-card contact-section">
    <div class="contact-section__grid">
      <div class="contact-section__info">
        <div class="contact-section__text">
          <h3 class="home-card__title home-card__title--left">{{ CONTACT_SECTION.title }}</h3>
          <BrandTitle tag="p" align="left" lowercase-in class="contact-section__company" />
          <p v-for="line in CONTACT_SECTION.lines" :key="line" class="contact-section__line">{{ line }}</p>
          <p class="font-script text-brand contact-section__hint">{{ CONTACT_SECTION.qrHint }}</p>
        </div>

        <div class="contact-section__qrs">
          <a
            v-for="qr in CONTACT_QR_CODES"
            :key="qr.label"
            :href="qr.href"
            class="contact-section__qr"
            :aria-label="qr.label"
            target="_blank"
            rel="noopener noreferrer"
          >
            <img :src="qr.src" :alt="qr.alt" />
          </a>
        </div>
      </div>

      <figure class="contact-section__map">
        <img :src="contactMapImg" :alt="`${SITE_NAME} location map`" />
      </figure>
    </div>
  </section>
</template>

<style scoped>
.contact-section__info {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.75rem;
  min-height: 100%;
}

.contact-section__company {
  margin: 0 0 0.35rem;
  font-size: clamp(1.1rem, 4vw, var(--font-company));
  font-weight: 700;
}

.contact-section__line {
  margin: 0;
  font-size: clamp(0.95rem, 3.5vw, var(--font-body));
  line-height: 1.67;
  color: #333;
}

.contact-section__hint {
  margin: 0.65rem 0 0;
  font-size: clamp(0.95rem, 3.5vw, var(--font-qr-hint, var(--font-body-lg)));
  font-weight: 700;
}

.contact-section__qr {
  display: block;
}

.contact-section__qr img {
  display: block;
  width: 100%;
  aspect-ratio: 1;
  object-fit: contain;
  background: #fff;
  border: 1px solid #ccc;
}

.contact-section__map {
  margin: 0;
  height: 100%;
}

.contact-section__map img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  border: 1px solid #ccc;
}
</style>
