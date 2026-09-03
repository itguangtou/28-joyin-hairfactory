<script setup lang="ts">
import type { SectionParagraph } from '@/constants/sections'

defineProps<{
  title: string
  titleCentered?: boolean
  image: string
  imageAlt: string
  imagePosition?: 'left' | 'right'
  imageFill?: boolean
  paragraphs?: SectionParagraph[]
}>()
</script>

<template>
  <section class="info-section home-section home-card">
    <h3 v-if="titleCentered" class="home-card__title">{{ title }}</h3>

    <div
      class="info-section__grid"
      :class="[
        imagePosition === 'left' ? 'info-section__grid--image-left' : 'info-section__grid--image-right',
        { 'info-section__grid--fill': imageFill },
      ]"
    >
      <div class="info-section__content">
        <h3 v-if="!titleCentered" class="home-card__title home-card__title--left">{{ title }}</h3>
        <div class="info-section__body">
          <p
            v-for="(item, index) in paragraphs"
            :key="index"
            :class="{ 'info-section__bold': item.bold }"
          >
            {{ item.text }}
          </p>
          <slot />
        </div>
      </div>

      <figure class="info-section__figure" :class="{ 'info-section__figure--fill': imageFill }">
        <img
          :src="image"
          :alt="imageAlt"
          class="info-section__image"
          :class="{ 'info-section__image--fill': imageFill }"
        />
      </figure>
    </div>
  </section>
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

.info-section__bold {
  font-weight: 700;
}

.info-section__figure {
  margin: 0;
}

.info-section__image--fill {
  object-fit: cover;
  object-position: center;
}
</style>
