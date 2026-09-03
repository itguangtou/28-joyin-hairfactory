<script setup lang="ts">
import { PAYMENT_ICONS } from '@/constants/brand-icons'
import { PAYMENT_SECTION } from '@/constants/sections'
</script>

<template>
  <section class="home-section home-card payment-section">
    <h3 class="home-card__title">{{ PAYMENT_SECTION.title }}</h3>
    <div class="payment-section__grid">
      <article v-for="(text, index) in PAYMENT_SECTION.columns" :key="index">
        <p>{{ text }}</p>
      </article>
    </div>
    <div class="payment-section__logos" aria-label="Accepted payment and shipping partners">
      <img
        v-for="icon in PAYMENT_ICONS"
        :key="icon.alt"
        :src="icon.src"
        :alt="icon.alt"
        class="payment-section__logo"
      />
    </div>
  </section>
</template>

<style scoped>
.payment-section__grid p {
  margin: 0;
  line-height: 1.71;
  color: #333;
}

.payment-section__logos {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem 1rem;
  padding: 0.65rem 0.25rem 0.15rem;
  border-top: 1px solid #ececec;
}
</style>
