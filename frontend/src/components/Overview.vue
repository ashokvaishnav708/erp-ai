<template>
    <div class="w-full flex justify-center m-4">
        <UCard :ui="{ root: 'w-[90%]' }" title="Overview">
            sadsa
        </UCard>
    </div>
        
</template>
<script setup lang="ts">
import { watch } from 'vue';
import { useOverview } from '../compositions/useOverview';

const { isLoading, fetchOverviewData, overviewData } = useOverview();

watch(isLoading, () => {
    if (isLoading.value === false) {
        console.log("Data loaded");
    }
    else {
        console.log("loading");
    }
});

await fetchOverviewData();

console.log(overviewData.value);

</script>