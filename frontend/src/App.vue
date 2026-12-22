<script setup lang="ts">
import Header from './components/Header.vue';
import Overview from './components/Overview.vue';

</script>

<template>
  <UApp class="min-h-screen min-w-screen flex">
    <Header />
    <UMain :ui="{ base: 'items-center w-full' }">
      <Overview />
    </UMain>
  </UApp>
</template>