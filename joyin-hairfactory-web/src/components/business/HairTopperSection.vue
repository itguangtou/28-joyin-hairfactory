<script setup lang="ts">
import { HAIR_TOPPER_THUMBS, SECTION_IMAGES } from '@/constants/section-images'
import { HAIR_TOPPER_SECTION } from '@/constants/sections'
</script>

<template>
  <section class="home-section home-card">
    <h3 class="home-card__title">{{ HAIR_TOPPER_SECTION.title }}</h3>
    <div class="home-hair-topper-panel">
      <div class="home-hair-topper-panel__content">
        <div class="home-hair-topper-panel__body">
          <p v-for="(line, index) in HAIR_TOPPER_SECTION.paragraphs" :key="index">{{ line }}</p>
        </div>
        <div class="home-hair-topper-thumbs">
          <figure v-for="item in HAIR_TOPPER_THUMBS" :key="item.alt">
            <img :src="item.src" :alt="item.alt" />
          </figure>
        </div>
      </div>
      <figure class="home-hair-topper-panel__chart">
        <img :src="SECTION_IMAGES.hairTopperMain" :alt="HAIR_TOPPER_SECTION.mainAlt" />
      </figure>
    </div>
  </section>
</template>
