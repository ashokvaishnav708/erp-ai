<template>
    <UHeader>
        <template #default>
            <UNavigationMenu :items="navigationItems" />
        </template>
    </UHeader>
</template>
<script setup lang="ts">
import { ref } from 'vue';
import type { NavigationMenuItem } from '@nuxt/ui';

const navigationItems = ref<NavigationMenuItem[]>([
    { name: 'overview', label: 'Overview' }
]);
</script>