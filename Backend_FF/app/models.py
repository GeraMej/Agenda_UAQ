from sqlalchemy import Column, Integer, String, Enum, Boolean, DateTime, ForeignKey, Text, Time, Date
from sqlalchemy.orm import relationship
from .database import Base
import enum

class PacienteTypeEnum(str, enum.Enum):
    publico = "publico"
    trabajador = "trabajador"
    
class CitaEstatusEnum(str, enum.Enum):
    Agendada = "agendada"
    Completada = "completada"
    cancelada = "cancelada"
    reagendada = "reagendada"
    no_show = "no_show"
    
class Especialidad(Base):
    __tablename__ = "especialidades"
    id= Column(Integer, primary_key=True)
    nombre = Column(String(120), nullable=False)
    descripcion = Column(Text, nullable=True)

class Doctor(Base):
    __tablename__ = "doctores"
    id = Column(Integer, primary_key=True)
    nombre_completo = Column(String(200), nullable=False)
    Especialidad_id = Column(Integer, ForeignKey("especialidades.id"), nullable=True)
    cedula = Column(String(80), nullable=True)
    cedula_especialidad = Column(String(80), nullable=True)
    tipo_pacientes = Column(Enum("publico","trabajador","ambos", name="tipo_pacientes_enum"), default="ambos")
    especialidad = relationship("Especialidad", backref="doctores")
    availabilities = relationship("DisponibilidadDoctor", backref="doctor", cascade="all, delete-orphan")

class DisponibilidadDoctor(Base):
    __tablename__ = "disponibilidad_doctor"
    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("doctor.id"), nullable=False)
    dia_de_la_semana = Column(Integer, nullable=False)  # 1=lunes .. 7=domingo
    entrada = Column(Time, nullable=False)
    salida = Column(Time, nullable=False)
    esta_activo = Column(Boolean, default=True)
    
class Empleado(Base):
    __tablename__ = "Empleados"
    id = Column(Integer, primary_key=True)
    matricula_empleado = Column(String(80), unique=True, nullable=False)
    Nombre_completo = Column(String(200), nullable=False)
    departmento = Column(String(120), nullable=True)
    
class Pacientes(Base):
    __tablename__ = "pacientes"
    id = Column(Integer, primary_key=True)
    nombre_completo = Column(String(200), nullable=False)
    matricula = Column(String(80), nullable=True)
    telefono = Column(String(50), nullable=True)
    email = Column(String(150), nullable=True)
    tipo_paciente = Column(Enum(PatientTypeEnum), default=PatientTypeEnum.public)
    es_primera_vez = Column(Boolean, default=True)
    necesita_actualizar_historia_clinica = Column(Boolean, default=False)
    contador_cancelaciones = Column(Integer, default=0)
    esta_bloqueado = Column(Boolean, default=False)
    razon_de_bloqueo = Column(String(255), nullable=True)

class PacienteBeneficiario(Base):
    __tablename__ = "paciente_beneficiario"
    id = Column(Integer, primary_key=True)
    matricula_empleado = Column(Integer, ForeignKey("employees.id"), nullable=False)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"), nullable=False)
    parentesco = Column(String(80), nullable=True)
    
class Citas(Base):
    __tablename__ = "citas"
    id = Column(Integer, primary_key=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctores.id"), nullable=False)
    start_datetime = Column(DateTime, nullable=False)
    end_datetime = Column(DateTime, nullable=False)
    status = Column(Enum(AppointmentStatusEnum), default=AppointmentStatusEnum.scheduled)
    unidad = Column(String(80), nullable=True)
    source = Column(String(80), nullable=True)
    notes = Column(Text, nullable=True)
    created_by = Column(Integer, nullable=True)
    patient = relationship("Paciente")
    doctor = relationship("Doctor")

class AuditoriaCitas(Base):
    __tablename__ = "auditoria_citas"
    id = Column(Integer, primary_key=True)
    cita_id = Column(Integer, ForeignKey("citas.id"), nullable=False)
    status_viejo = Column(String(50), nullable=True)
    status_nuevo = Column(String(50), nullable=False)
    cambiado_por = Column(Integer, nullable=True)
    fecha_cambio = Column(DateTime, nullable=False)
    razon = Column(Text, nullable=True)