<script setup>
import { ref, computed, watch } from 'vue';
import { useRoute } from 'vue-router';
import { schemas } from './formSchemas';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

const props = defineProps({
  fields: { type: Array, default: null },
  endpoint: { type: String, default: '' },
  submitLabel: { type: String, default: 'Save' }
});

const route = useRoute();
const emit = defineEmits(['saved']);
const formData = ref({});
const loading = ref(false);
const errorMessage = ref('');

// Use passed props first; fall back to route meta/query if visited directly via RouterLink
const activeFields = computed(() => {
  if (props.fields) return props.fields;
  const schemaKey = route.meta?.schema || route.query?.type;
  return Array.isArray(schemas[schemaKey]) ? schemas[schemaKey] : [];
});

const activeEndpoint = computed(() => {
  return props.endpoint || route.meta?.endpoint || '';
});



const buildRequestUrl = (endpoint) => {
  if (/^https?:\/\//i.test(endpoint)) {
    return endpoint;
  }
  const base = API_BASE_URL.replace(/\/+$/, '');
  const path = endpoint.startsWith('/') ? endpoint : `/${endpoint}`;
  return `${base}${path}`;
};





const resetForm = () => {
  const initial = {};
  (activeFields.value || []).forEach(f => {
    initial[f.name] = f.default ?? '';
  });
  formData.value = initial;
};

watch(activeFields, resetForm, { immediate: true });

const handleSubmit = async () => {
  if (!activeEndpoint.value) {
    errorMessage.value = 'No API endpoint configured for this form.';
    return;
  }

  loading.value = true;
  errorMessage.value = '';
  

  const url = buildRequestUrl(activeEndpoint.value);


  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(formData.value)
    });

    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      throw new Error(errData.error || `Request failed (${res.status})`);
    }

    const created = await res.json();
    emit('saved', created);
    resetForm();
  } catch (err) {
    errorMessage.value = err.message;
  } finally {
    loading.value = false;
  }
};
</script>

<template>
    <div class="form-card">
        <form @submit.prevent="handleSubmit">
            <div v-for="field in activeFields" :key="field.name">
                <label :for="field.name">{{ field.label }}</label>

                <select
                    v-if="field.type === 'select'"
                    :id="field.name"
                    v-model="formData[field.name]"
                    required
                >
                    <option
                    v-for="opt in field.options"
                    :key="opt.value ?? opt"
                    :value="opt.value ?? opt"
                    >
                    {{ opt.label ?? opt }}
                    </option>
                </select>

                <input
                    v-else
                    :id="field.name"
                    v-model="formData[field.name]"
                    :type="field.type || 'text'"
                    :step="field.step"
                    :required="field.required !== false"
                />
            </div>

            <p v-if="errorMessage" style="color: crimson;">{{ errorMessage }}</p>
               
            <div style="display: flex; gap: 1rem;">
              <button type="submit" :disabled="loading" class="rounded custom-button" style="font-size: 18px">
                <b>{{ loading ? 'Saving...' : submitLabel }}</b>
              </button>

              <div class="rounded custom-button">
                <RouterLink to="/dashboard"><b>Cancel</b></RouterLink>         
              </div>       
            </div>
        </form>
  </div>
</template>