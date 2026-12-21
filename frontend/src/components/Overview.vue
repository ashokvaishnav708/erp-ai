<template>
    <div class="w-full flex justify-center m-4">
        <UCard :ui="{ root: 'w-[90%]', body: 'flex flex-col gap-2' }" :title="`Overview: ${overviewData['latest']?.toDateString()}`">
            <UTabs :items="tabsItems">
                <template #content="{ item }" #[item.label]>

                    <UTable :data="item.values" class="flex-1" />
                </template>
            </UTabs>
        </UCard>
    </div>
        
</template>
<script setup lang="ts">
import { computed, onMounted } from 'vue';
import { useOverview } from '../compositions/useOverview';
import type { TabsItem } from '@nuxt/ui';

const { fetchOverviewData, overviewData } = useOverview();

onMounted(async () => {
    await fetchOverviewData();
});

const tabsItems = computed(() =>  Object.keys(overviewData.value).reduce<TabsItem[]>((acc, key) => {
        if (key === 'latest') return acc;
        acc = [...acc, { label: key, values: [...overviewData.value[key]] } ];
        return acc;
    }, [])
); 

const tableData = computed(() =>  Object.keys(overviewData.value).reduce((acc, key) => {
        if (key === 'latest') return acc;
        acc = [...acc, [...overviewData.value[key]]];
        return acc;
    }, [])
); 

console.log(tableData.value);

</script>