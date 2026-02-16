<template>
  <div>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
      <div class="container-fluid">
        <a class="navbar-brand">Clínica Odontológica</a>
        <div>
          <router-link class="btn btn-light me-2" to="/">Dashboard</router-link>
          <router-link class="btn btn-light me-2" to="/doctores">Doctores</router-link>
          <router-link class="btn btn-light me-2" to="/pacientes">Pacientes</router-link>
          <router-link class="btn btn-light" to="/citas">Citas</router-link>
        </div>
      </div>
    </nav>

    <div class="container mt-4">
      <router-view />
    </div>
  </div>
</template>