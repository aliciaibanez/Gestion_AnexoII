-- Estructura de base de datos para el Plan de Formación (Anexo II)

CREATE DATABASE IF NOT EXISTS gestion_FFE;
USE gestion_FFE;

-- 1. TABLA GENERAL DE PERSONAS
-- Centraliza a directores, tutores, alumnos y contactos para evitar duplicidad 
CREATE TABLE personas (
    id_persona INT AUTO_INCREMENT PRIMARY KEY,
    nif_nie_pasaporte VARCHAR(20) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    email VARCHAR(150),
    telefono VARCHAR(20)
);

-- 2. CENTROS EDUCATIVOS
CREATE TABLE centros_educativos (
    id_centro INT AUTO_INCREMENT PRIMARY KEY,
    codigo_centro VARCHAR(20) UNIQUE NOT NULL, 
    denominacion VARCHAR(255) NOT NULL,
    cif VARCHAR(20),
    email VARCHAR(150),
    telefono VARCHAR(20)
);

-- 3. ASIGNACIÓN DE CARGOS EN EL CENTRO (Histórico)
-- Permite que el director o tutor cambie cada año
CREATE TABLE cargos_centro (
    id_cargo INT AUTO_INCREMENT PRIMARY KEY,
    id_centro INT,
    id_persona INT,
    curso_academico VARCHAR(10) NOT NULL, 
    tipo_cargo ENUM('DIRECTOR', 'TUTOR_CENTRO') NOT NULL,
    FOREIGN KEY (id_centro) REFERENCES centros_educativos(id_centro),
    FOREIGN KEY (id_persona) REFERENCES personas(id_persona)
);

-- 4. EMPRESAS U ORGANISMOS EQUIPARADOS
CREATE TABLE empresas (
    id_empresa INT AUTO_INCREMENT PRIMARY KEY,
    cif VARCHAR(20) UNIQUE NOT NULL, 
    denominacion VARCHAR(255) NOT NULL,
    direccion VARCHAR(255),
    poblacion VARCHAR(100),
    email VARCHAR(150),
    telefono VARCHAR(20)
);

-- 5. ASIGNACIÓN DE TUTORES DE EMPRESA (Histórico)
-- Maneja el cambio de tutores de empresa por año o periodo 
CREATE TABLE tutores_empresa (
    id_tutor_empresa INT AUTO_INCREMENT PRIMARY KEY,
    id_empresa INT,
    id_persona INT,
    curso_academico VARCHAR(10) NOT NULL,
    FOREIGN KEY (id_empresa) REFERENCES empresas(id_empresa),
    FOREIGN KEY (id_persona) REFERENCES personas(id_persona)
);

-- 6. CICLOS FORMATIVOS Y MÓDULOS
CREATE TABLE ciclos_formativos (
    id_ciclo INT AUTO_INCREMENT PRIMARY KEY,
    codigo_ciclo VARCHAR(20) UNIQUE, 
    nombre_ciclo VARCHAR(255) NOT NULL 
);

CREATE TABLE modulos_profesionales (
    id_modulo INT AUTO_INCREMENT PRIMARY KEY,
    id_ciclo INT,
    codigo_modulo VARCHAR(20), 
    nombre_modulo VARCHAR(255), 
    FOREIGN KEY (id_ciclo) REFERENCES ciclos_formativos(id_ciclo)
);

-- 7. RESULTADOS DE APRENDIZAJE (RA)
-- Definición estándar de los RA según el currículo
CREATE TABLE resultados_aprendizaje (
    id_ra INT AUTO_INCREMENT PRIMARY KEY,
    id_modulo INT,
    identificador_ra VARCHAR(10), 
    descripcion TEXT, 
    FOREIGN KEY (id_modulo) REFERENCES modulos_profesionales(id_modulo)
);

-- 8. DATOS ESPECÍFICOS DEL ALUMNO
CREATE TABLE alumnos (
    id_persona INT PRIMARY KEY,
    nuss VARCHAR(20), 
    FOREIGN KEY (id_persona) REFERENCES personas(id_persona)
);

-- 9. PERIODO DE FORMACIÓN (Relación Alumno-Empresa-Curso)
-- Aquí se gestiona que un alumno pueda estar en varias empresas. GNR: General INT: Intensivo
CREATE TABLE periodos_formacion (
    id_periodo INT AUTO_INCREMENT PRIMARY KEY,
    id_persona_alumno INT,
    id_tutor_empresa INT,
    id_tutor_centro INT,
    curso_academico VARCHAR(10),
    fecha_inicio DATE, 
    fecha_fin DATE, 
    horas_totales INT, 
    exencion_parcial BOOLEAN DEFAULT FALSE, 
    regimen ENUM('GNR', 'INT'),
    FOREIGN KEY (id_persona_alumno) REFERENCES alumnos(id_persona),
    FOREIGN KEY (id_tutor_empresa) REFERENCES tutores_empresa(id_tutor_empresa),
    FOREIGN KEY (id_tutor_centro) REFERENCES cargos_centro(id_cargo)
);

-- 10. PLANIFICACIÓN DE RESULTADOS DE APRENDIZAJE POR PERIODO
-- Indica qué RA se trabajará en el centro y cuál en la empresa para cada alumno y periodo
CREATE TABLE planificacion_ra (
    id_planificacion INT AUTO_INCREMENT PRIMARY KEY,
    id_periodo INT,
    id_ra INT,
    se_desarrolla_en_centro BOOLEAN DEFAULT FALSE, 
    se_desarrolla_en_empresa BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (id_periodo) REFERENCES periodos_formacion(id_periodo),
    FOREIGN KEY (id_ra) REFERENCES resultados_aprendizaje(id_ra),
    UNIQUE(id_periodo, id_ra) -- Evita que un RA se asigne dos veces al mismo periodo
);
