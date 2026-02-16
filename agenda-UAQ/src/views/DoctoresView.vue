<template>
    <div>
        <h2 class="mb-4">Gestión de Doctores</h2>

        <!-- formulario -->
         <div class="card p-4 bn-4 shadow-sm">
            <h5>{{ isEditing ? 'Editar Doctor' : 'Agregar Doctor' }}</h5>

            <form @submit.prevent = "saveDoctor">
                <div class="row">
                    <div class="col-md-4 mb-3">
                        <label class="form-label">Nombre:</label>
                        <input v-model="form.nombre" type="text" class="form-control" required>
                    </div>

                    <div class="col-md-4 mb-3">
                       <label class="form-label">Especialidad:</label>
                       <input v-model="form.especialidad" type="text" class="form-control" required>
                    </div>

                    <div class="col-md-4 mb-3">
                       <label class="form-label">Cedula profecional:</label> 
                       <input v-model="form.cedula" type="text" class="form-control" required>
                    </div>
                </div>
                <button class="btn btn-primary me-2">
                        {{ isEditing ? 'Actualizar' : 'Guardar' }}
                    </button>

                    <button
                        v-if="isEditing"
                        type="button"
                        class="btn btn-secondary"
                        @click="cancelEdit" 
                    >
                        Cancelar
                    </button>
            </form>
         </div>
        <!-- Tabla -->
         <div class="card p-3 shadow-sm">
            <table class="table table-striped">
                <thead>
                    <tr>
                        <th>Nombre</th>
                        <th>Especialidad</th>
                        <th>Cédula</th>
                        <th>Acciones</th>
                    </tr>
                </thead>

                <tbody>
                    <tr v-for="doctor in doctors" :key="doctor.id">
                        <td>{{ doctor.nombre }}</td>
                        <td>{{ doctor.especialidad }}</td>
                        <td>{{ doctor.cedula }}</td>
                        <td>
                            <button
                            class="btn btn-warning btn-sm me-2"
                            @click="editDoctor(doctor)"
                            >
                                Editar
                            </button>

                            <button
                            class="btn btn-danger btn-sm"
                            @click="deleteDoctor(doctor.id)"
                            >
                            Eliminar
                            </button>
                        </td>
                    </tr>
                    <tr v-if="doctors.length === 0">
                        <td colspan="4" class="text-center text-muted">
                            No hay doctores registrados
                        </td>
                    </tr>
                </tbody>
            </table>
         </div>
    </div>
</template>

<script setup>
import {ref} from 'vue'
const doctors = ref([])

const isEditing = ref(false)
const editingId = ref(null)

const form = ref({
    nombre:'',
    especialidad:'',
    cedula: ''
})
const reseteForm = () => {
    form.value = {
        nombre: '',
        especialidad:'',
        cedula: ''
    }
}

const saveDococtor = () => {
    if(isEditing.value){
        const index = doctor.value.findIndex (d => d.id === editingId.value)
        doctors.value[index] = {
            id: editingId.value,
            ...form.value
        }

        isEditing.value = false
        editingId.value = null
    }else{
        doctors.value.push({
            id: Date.now(),
            ...form.value
        })
    }
    reseteForm()
}

const editDoctor = (doctor) => {
    form.value ={... doctor}
    isEditing.value = true
    editingId.value = doctor.id
}

const deleteDoctor = (id) => {
    if(confirm('¿Seguro que quieres eliminar este doctor')){
        doctors.value = doctors.value.filter(d => d.id !== id)
    }
}

const cancelEdit = () =>{
    reseteForm()
    isEditing.value = false
    editingId.value = null
}
</script>