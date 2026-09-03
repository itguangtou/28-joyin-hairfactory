<script setup lang="ts">
import { SOCIAL_ASSETS, SOCIAL_LINKS, SOCIAL_URLS } from '@/constants/brand-icons'
import { SOCIAL_SECTION } from '@/constants/sections'
import { SITE_NAME } from '@/constants/site'
</script>

<template>
  <section class="home-section home-card social-section">
    <div class="social-section__grid">
      <div class="social-section__content">
        <div class="social-section__text">
          <h3 class="home-card__title home-card__title--left">{{ SOCIAL_SECTION.title }}</h3>
          <p class="social-section__body">
            {{ SOCIAL_SECTION.body }}
            {{ SOCIAL_SECTION.extra }}
          </p>
          <p class="font-script text-brand social-section__cta">{{ SOCIAL_SECTION.cta }}</p>
        </div>

        <div class="social-section__actions">
          <a
            :href="SOCIAL_URLS.facebook"
            target="_blank"
            rel="noopener noreferrer"
            :aria-label="`Visit ${SITE_NAME} on Facebook`"
            class="social-section__click-link"
          >
            <img :src="SOCIAL_ASSETS.clickHere" alt="Click here" class="social-section__click" />
          </a>
          <a
            v-for="item in SOCIAL_LINKS"
            :key="item.label"
            :href="item.href"
            class="social-section__link"
            :aria-label="item.label"
            target="_blank"
            rel="noopener noreferrer"
          >
            <img :src="item.icon" :alt="item.alt" class="social-section__icon" />
          </a>
        </div>
      </div>

      <figure class="social-section__media">
        <img :src="SOCIAL_ASSETS.grid" :alt="`${SITE_NAME} daily production highlights`" />
      </figure>
    </div>
  </section>
</template>

<style scoped>
.social-section__content {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 1rem;
  min-height: 100%;
}

.social-section__body {
  margin: 0.35rem 0 0;
  font-size: clamp(0.95rem, 3.5vw, var(--font-body-lg));
  line-height: 1.75;
  font-weight: 700;
  color: #333;
}

.social-section__cta {
  margin: 0.45rem 0 0;
  font-size: clamp(1.15rem, 4vw, var(--font-cta-script));
  line-height: 1.45;
  font-weight: 600;
}

.social-section__click-link,
.social-section__link {
  display: inline-flex;
  flex: 0 0 auto;
}

.social-section__media {
  margin: 0;
}

.social-section__media img {
  display: block;
  width: 100%;
  height: auto;
  border: 1px solid #ccc;
}
</style>
