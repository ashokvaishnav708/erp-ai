<template>
    <div class="w-full flex justify-center m-4">
        <UCard :ui="{ root: 'w-[90%]' }" title="Overview">
            sadsa
        </UCard>
    </div>
        
</template>
<script setup lang="ts">
import { api } from '../apis/api';


const materials = [];

const { data } = await api.get('/overview');

console.log(data);

</script>