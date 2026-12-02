<script setup lang="ts">
import heroShowcaseImg from '@/assets/images/hero-showcase.jpg'
import heroWorkshopImg from '@/assets/images/hero-workshop.jpg'
import brandLogoImg from '@/assets/images/logo.png'
import BrandTitle from '@/components/business/BrandTitle.vue'
import { HERO_CONTENT } from '@/constants/hero'
import { SITE_NAME } from '@/constants/site'
</script>

<template>
  <section class="hero">
    <BrandTitle tag="h1" class="hero__site-title" />

    <div class="hero__card">
      <div class="hero__card-bg" />

      <header class="hero__header">
        <div class="hero__logo">
          <img :src="brandLogoImg" :alt="SITE_NAME" class="hero__logo-img" />
        </div>

        <div class="hero__headline">
          <h2 class="hero__welcome">{{ HERO_CONTENT.headline }}</h2>
          <p class="hero__subtitle">{{ HERO_CONTENT.subtitle }}</p>
        </div>
      </header>

      <div class="hero__divider" />

      <div class="hero__body">
        <div class="hero__workshop">
          <img
            :src="heroWorkshopImg"
            :alt="HERO_CONTENT.workshopAlt"
            class="hero__workshop-img"
          />
        </div>

        <div class="hero__aside">
          <p class="hero__bullets-intro">{{ HERO_CONTENT.bulletsIntro }}</p>
          <ul class="hero__bullets">
            <li v-for="item in HERO_CONTENT.bullets" :key="item">{{ item }}</li>
          </ul>

          <div class="hero__hexagon">
            <div class="hero__hexagon-frame">
              <img
                :src="heroShowcaseImg"
                :alt="HERO_CONTENT.showcaseAlt"
                class="hero__hexagon-img"
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.hero {
  margin-bottom: 1.25rem;
}

.hero__card-bg {
  position: absolute;
  inset: 0;
  background: linear-gradient(110deg, var(--hero-bg-start) 0%, var(--hero-bg-mid) 45%, var(--hero-bg-end) 100%);
  z-index: 0;
}

.hero__logo {
  display: flex;
  justify-content: center;
}

.hero__logo-img {
  display: block;
  width: clamp(120px, 28vw, 180px);
  height: auto;
}

.hero__headline {
  width: 100%;
  padding-top: 0.15rem;
}

.hero__welcome {
  margin: 0;
  padding-bottom: 0.35rem;
  border-bottom: 2px solid var(--hero-border);
  font-family: var(--font-display);
  font-size: clamp(1.15rem, 4.5vw, 1.85rem);
  font-weight: 600;
  letter-spacing: 0.01em;
  line-height: 1.3;
  color: var(--brand-dark);
}

.hero__subtitle {
  margin: 0.55rem 0 0;
  font-family: var(--font-body);
  font-size: clamp(0.85rem, 3.5vw, 1.05rem);
  font-weight: 400;
  line-height: 1.5;
  color: var(--brand-muted);
}

.hero__divider {
  position: relative;
  z-index: 1;
  height: 1px;
  margin: 0 0.75rem;
  background: rgba(255, 255, 255, 0.75);
}

@media (min-width: 56.25rem) {
  .hero__divider {
    margin: 0 1.5rem;
  }
}

.hero__workshop {
  display: flex;
  align-items: stretch;
}

.hero__bullets-intro {
  margin: 0;
  padding: 0.5rem 0 0 0.25rem;
  font-family: var(--font-body);
  font-size: clamp(0.85rem, 3.5vw, 1rem);
  font-weight: 400;
  line-height: 1.65;
  color: var(--brand-muted);
}

.hero__bullets {
  margin: 0.45rem 0 0;
  padding: 0 0 0 0.25rem;
  list-style: none;
  font-family: var(--font-body);
  font-size: clamp(0.85rem, 3.5vw, 1rem);
  font-weight: 400;
  line-height: 1.65;
  color: var(--brand-muted);
}

.hero__bullets li {
  display: flex;
  gap: 0.4rem;
}

.hero__bullets li::before {
  content: '•';
  flex-shrink: 0;
}

.hero__bullets li + li {
  margin-top: 0.35rem;
}

.hero__hexagon-frame {
  position: relative;
  width: clamp(140px, 36vw, 230px);
  height: clamp(161px, 41vw, 264px);
  clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
  background: linear-gradient(145deg, #d4a24e, #9a6b1f 38%, #e8c170 68%, #8b5e14);
  padding: 4px;
}

.hero__hexagon-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center top;
  clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
}

@media (min-width: 56.25rem) {
  .hero__logo-img {
    width: 180px;
  }

  .hero__divider {
    margin: 0 1.5rem;
  }

  .hero__headline {
    text-align: center;
  }
}
</style>
