<script setup lang="ts">
import { SITE_NAME, SITE_NAME_LINE1, SITE_NAME_LINE2 } from '@/constants/site'

withDefaults(
  defineProps<{
    tag?: 'h1' | 'h2' | 'h3' | 'p' | 'span'
    align?: 'center' | 'left'
    uppercase?: boolean
    lowercaseIn?: boolean
  }>(),
  {
    tag: 'span',
    align: 'center',
    uppercase: false,
    lowercaseIn: false,
  },
)
</script>

<template>
  <component
    :is="tag"
    class="brand-title"
    :class="[
      align === 'left' ? 'brand-title--left' : 'brand-title--center',
      uppercase ? 'brand-title--uppercase' : null,
      lowercaseIn ? 'brand-title--company' : null,
    ]"
    :aria-label="SITE_NAME"
  >
    <template v-if="lowercaseIn">
      <span class="brand-title__part">
        <span class="brand-title__upper">{{ SITE_NAME_LINE1.replace(/\s+in$/i, '') }}</span
        ><span class="brand-title__in"> in</span>
      </span>
      <span class="brand-title__part brand-title__upper">{{ SITE_NAME_LINE2 }}</span>
    </template>
    <template v-else>
      <span class="brand-title__part">{{ SITE_NAME_LINE1 }}</span>
      <span class="brand-title__part">{{ SITE_NAME_LINE2 }}</span>
    </template>
  </component>
</template>

<style scoped>
.brand-title {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 0.28em;
  margin: 0;
  line-height: inherit;
}

.brand-title--center {
  display: flex;
  width: 100%;
  justify-content: center;
  text-align: center;
}

.brand-title--left {
  justify-content: flex-start;
  text-align: left;
}

.brand-title--uppercase {
  text-transform: uppercase;
}

.brand-title--company .brand-title__upper {
  text-transform: uppercase;
}

.brand-title--company .brand-title__in {
  text-transform: lowercase;
}

.brand-title__part {
  display: inline;
}
</style>
