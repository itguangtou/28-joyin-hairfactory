<script setup lang="ts">
import '@/styles/home.scss'
import BrandTitle from '@/components/business/BrandTitle.vue'
import { HOME_PRODUCTS } from '@/constants/products'
import { COLOR_THUMBS, SECTION_IMAGES } from '@/constants/section-images'
import {
  HAIR_COLORS_COPY,
  HAIR_LENGTH_SECTION,
  HAIR_MATERIAL_SECTION,
  HAIR_RATIO_SECTION,
  HAIR_TEXTURES_SECTION,
  PACKAGING_SECTION,
  PRICE_LIST_SECTION,
} from '@/constants/sections'

import HeroBanner from '@/components/business/HeroBanner.vue'
import HairTopperSection from '@/components/business/HairTopperSection.vue'
import ContactSection from '@/components/business/ContactSection.vue'
import InfoSection from '@/components/business/InfoSection.vue'
import PaymentShippingSection from '@/components/business/PaymentShippingSection.vue'
import SocialFollowSection from '@/components/business/SocialFollowSection.vue'
</script>

<template>
  <div class="home-page min-w-[320px] overflow-x-hidden">
    <div class="home-page__container">
      <HeroBanner />

      <section class="home-section home-product-section">
        <div class="home-product-grid">
          <article v-for="product in HOME_PRODUCTS" :key="product.title" class="home-product-card">
            <h3 class="home-product-card__title">{{ product.title }}</h3>
            <div class="home-product-card__body">
              <img :src="product.image" :alt="product.title" />
              <div class="home-product-card__text">
                <p v-for="(line, index) in product.paragraphs" :key="index">
                  {{ line }}
                </p>
              </div>
            </div>
          </article>
        </div>
      </section>

      <HairTopperSection />

      <InfoSection
        :title="HAIR_MATERIAL_SECTION.title"
        :paragraphs="HAIR_MATERIAL_SECTION.paragraphs"
        :image="SECTION_IMAGES.hairMaterial"
        :image-alt="HAIR_MATERIAL_SECTION.imageAlt"
        :image-position="HAIR_MATERIAL_SECTION.imagePosition"
      />

      <section class="home-section home-card">
        <h3 class="home-card__title">{{ HAIR_COLORS_COPY.title }}</h3>
        <div class="home-color-panel">
          <figure class="home-color-panel__chart">
            <img :src="SECTION_IMAGES.hairColorsChart" :alt="HAIR_COLORS_COPY.chartAlt" />
          </figure>
          <div class="home-color-panel__right">
            <ul class="home-color-panel__list">
              <li v-for="(item, index) in HAIR_COLORS_COPY.items" :key="index">
                {{ index + 1 }}. {{ item }}
              </li>
            </ul>
            <div class="home-color-thumbs">
              <figure v-for="item in COLOR_THUMBS" :key="item.label">
                <img :src="item.src" :alt="item.alt" />
                <figcaption>{{ item.label }}</figcaption>
              </figure>
            </div>
          </div>
        </div>
      </section>

      <InfoSection
        :title="HAIR_RATIO_SECTION.title"
        :paragraphs="HAIR_RATIO_SECTION.paragraphs"
        :image="SECTION_IMAGES.hairRatio"
        :image-alt="HAIR_RATIO_SECTION.imageAlt"
        :image-position="HAIR_RATIO_SECTION.imagePosition"
      />

      <section class="home-section home-card">
        <div class="info-section__grid info-section__grid--image-right info-section__grid--textures">
          <div class="info-section__content">
            <h3 class="home-card__title home-card__title--left">{{ HAIR_TEXTURES_SECTION.title }}</h3>
            <div class="info-section__body">
              <div class="home-texture-list">
                <p v-for="item in HAIR_TEXTURES_SECTION.textures" :key="item">{{ item }}</p>
              </div>
              <p>{{ HAIR_TEXTURES_SECTION.note }}</p>
            </div>
          </div>
          <figure class="info-section__figure info-section__figure--wide info-section__figure--textures">
            <img
              :src="SECTION_IMAGES.hairTextures"
              :alt="HAIR_TEXTURES_SECTION.imageAlt"
              class="info-section__image info-section__image--textures"
            />
          </figure>
        </div>
      </section>

      <section class="home-section home-card">
        <div class="info-section__grid info-section__grid--image-left">
          <figure class="info-section__figure info-section__figure--length">
            <img
              :src="SECTION_IMAGES.hairLength"
              :alt="HAIR_LENGTH_SECTION.imageAlt"
              class="info-section__image info-section__image--length"
            />
          </figure>
          <div class="info-section__content">
            <h3 class="home-card__title home-card__title--left">{{ HAIR_LENGTH_SECTION.title }}</h3>
            <div class="info-section__body">
              <p>{{ HAIR_LENGTH_SECTION.intro }}</p>
              <table class="home-table">
                <thead>
                  <tr>
                    <th>INCH</th>
                    <th>CM</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="[inch, cm] in HAIR_LENGTH_SECTION.table" :key="inch">
                    <td>{{ inch }}</td>
                    <td>{{ cm }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </section>

      <InfoSection
        :title="PACKAGING_SECTION.title"
        :title-centered="PACKAGING_SECTION.titleCentered"
        :paragraphs="PACKAGING_SECTION.paragraphs"
        :image="SECTION_IMAGES.packaging"
        :image-alt="PACKAGING_SECTION.imageAlt"
        :image-position="PACKAGING_SECTION.imagePosition"
      />

      <PaymentShippingSection />

      <InfoSection
        :title="PRICE_LIST_SECTION.title"
        :paragraphs="PRICE_LIST_SECTION.paragraphs"
        :image="SECTION_IMAGES.priceQuote"
        :image-alt="PRICE_LIST_SECTION.imageAlt"
        :image-position="PRICE_LIST_SECTION.imagePosition"
        image-fill
      >
        <ul class="home-checklist">
          <li v-for="item in PRICE_LIST_SECTION.checklist" :key="item">{{ item }}</li>
        </ul>
      </InfoSection>

      <SocialFollowSection />

      <ContactSection />
    </div>

    <footer class="footer-bar">
      <p class="footer-bar__copy">Copyright © {{ new Date().getFullYear() }}</p>
      <BrandTitle tag="p" class="footer-bar__brand" />
      <p class="footer-bar__copy">All rights reserved.</p>
    </footer>
  </div>
</template>

<style scoped>
.info-section__content {
  min-width: 0;
}

.info-section__body {
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
  font-size: var(--font-body-lg);
  line-height: 1.75;
  color: #333;
}

.info-section__body p {
  margin: 0;
}

.home-checklist {
  margin: 0.25rem 0 0;
  padding-left: 1.2rem;
  font-size: var(--font-body-sm);
  line-height: 2.06;
  font-weight: 700;
}

.home-checklist li + li {
  margin-top: 0.25rem;
}
</style>
