<template>
    <div class="w-full flex justify-center m-4">
        <UCard :ui="{ root: 'w-[90%]', body: 'flex flex-col gap-2' }" :title="`Overview: ${overviewData['latest']?.toDateString()}`">
            <UCard v-for="(data, i) in tableData" :key="i">
                <UTable :data="data" class="flex-1" />
            </UCard>
        </UCard>
    </div>
        
</template>
<script setup lang="ts">
import { computed, onMounted } from 'vue';
import { useOverview } from '../compositions/useOverview';

const { fetchOverviewData, overviewData } = useOverview();

onMounted(async () => {
    await fetchOverviewData();
});

const tableData = computed(() =>  Object.keys(overviewData.value).reduce((acc, key) => {
        if (key === 'latest') return acc;
        acc = [...acc, [...overviewData.value[key]]];
        return acc;
    }, [])
); 

console.log(tableData.value);

</script>