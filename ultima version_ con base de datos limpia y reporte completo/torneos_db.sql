-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1:3307
-- Tiempo de generación: 14-01-2026 a las 13:26:59
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `torneos_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `cancha`
--

CREATE TABLE `cancha` (
  `id_cancha` int(11) NOT NULL,
  `fk_id_sede` int(11) DEFAULT NULL,
  `nombre_cancha` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `cancha`
--

INSERT INTO `cancha` (`id_cancha`, `fk_id_sede`, `nombre_cancha`) VALUES
(1, 1, 'CANCHA 1'),
(2, 1, 'CANCHA 2'),
(3, 1, 'CANCHA 3'),
(4, 2, 'CANCHA 1'),
(5, 2, 'CANCHA 2'),
(6, 2, 'CANCHA 3');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `equipo`
--

CREATE TABLE `equipo` (
  `id_equipo` int(11) NOT NULL,
  `fk_id_torneo` int(11) DEFAULT NULL,
  `nombre` varchar(100) NOT NULL,
  `grupo` char(1) DEFAULT NULL,
  `puntaje_performance` int(11) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `equipo`
--

INSERT INTO `equipo` (`id_equipo`, `fk_id_torneo`, `nombre`, `grupo`, `puntaje_performance`) VALUES
(1, 1, 'AMARILLO', 'A', 0),
(2, 1, 'ROJO', 'A', 0),
(3, 1, 'CELESTE', 'B', 0),
(4, 1, 'AZUL', 'B', 0),
(5, 1, 'BLANCO', 'B', 0),
(6, 1, 'NEGRO', 'A', 0),
(7, 1, 'GRIS', 'A', 0),
(8, 1, 'VIOLETA', 'B', 0),
(9, 2, 'BOCA', 'B', 0),
(10, 2, 'RIVER', 'A', 0),
(11, 2, 'RANCING', 'B', 0),
(12, 2, 'INDEPENDIENTE', 'A', 0),
(13, 2, 'SAN LORENZO', 'B', 0),
(14, 2, 'BELGRANO', 'A', 0),
(15, 2, 'TALLERES', 'B', 0),
(16, 2, 'ATLETICO TUCUMAN', 'A', 0);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estadistica_jugador`
--

CREATE TABLE `estadistica_jugador` (
  `id_estadistica` int(11) NOT NULL,
  `fk_id_jugador` int(11) DEFAULT NULL,
  `fk_id_partido` int(11) DEFAULT NULL,
  `tipo_evento` enum('Gol','Amarilla','Roja') NOT NULL,
  `minuto` int(11) DEFAULT NULL,
  `fechas_sancion` int(11) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `estadistica_jugador`
--

INSERT INTO `estadistica_jugador` (`id_estadistica`, `fk_id_jugador`, `fk_id_partido`, `tipo_evento`, `minuto`, `fechas_sancion`) VALUES
(3, 1, 1, 'Gol', NULL, 0),
(4, 1, 1, 'Gol', NULL, 0),
(5, 3, 1, 'Roja', NULL, 1),
(6, 11, 2, 'Gol', NULL, 0),
(7, 12, 2, 'Gol', NULL, 0),
(8, 11, 2, 'Gol', NULL, 0),
(9, 13, 2, 'Gol', NULL, 0),
(10, 12, 2, 'Amarilla', NULL, 0),
(11, 7, 7, 'Gol', NULL, 0),
(12, 6, 7, 'Amarilla', NULL, 0),
(13, 15, 8, 'Gol', NULL, 0),
(14, 16, 8, 'Gol', NULL, 0),
(15, 9, 8, 'Amarilla', NULL, 0),
(16, 1, 3, 'Gol', NULL, 0),
(17, 1, 3, 'Gol', NULL, 0),
(18, 2, 3, 'Gol', NULL, 0),
(19, 12, 3, 'Amarilla', NULL, 0),
(20, 4, 4, 'Gol', NULL, 0),
(21, 14, 4, 'Gol', NULL, 0),
(22, 13, 4, 'Amarilla', NULL, 0),
(23, 5, 9, 'Gol', NULL, 0),
(24, 6, 9, 'Gol', NULL, 0),
(25, 10, 9, 'Amarilla', NULL, 0),
(26, 7, 10, 'Gol', NULL, 0),
(27, 8, 10, 'Gol', NULL, 0),
(28, 15, 10, 'Gol', NULL, 0),
(29, 15, 10, 'Gol', NULL, 0),
(30, 16, 10, 'Gol', NULL, 0),
(31, 16, 10, 'Gol', NULL, 0),
(32, 1, 5, 'Gol', NULL, 0),
(33, 2, 5, 'Amarilla', NULL, 0),
(34, 5, 11, 'Gol', NULL, 0),
(35, 5, 11, 'Gol', NULL, 0),
(36, 5, 11, 'Gol', NULL, 0),
(37, 16, 11, 'Gol', NULL, 0),
(38, 7, 12, 'Gol', NULL, 0),
(39, 10, 12, 'Gol', NULL, 0),
(40, 10, 12, 'Gol', NULL, 0),
(41, 2, 13, 'Gol', NULL, 0),
(42, 8, 13, 'Gol', NULL, 0),
(43, 12, 14, 'Gol', NULL, 0),
(44, 11, 14, 'Gol', NULL, 0),
(45, 4, 15, 'Gol', NULL, 0),
(46, 3, 15, 'Gol', NULL, 0),
(47, 15, 15, 'Gol', NULL, 0),
(48, 13, 16, 'Gol', NULL, 0),
(49, 6, 16, 'Gol', NULL, 0),
(50, 5, 16, 'Gol', NULL, 0),
(51, 5, 16, 'Gol', NULL, 0),
(52, 1, 17, 'Gol', NULL, 0),
(53, 3, 19, 'Gol', NULL, 0),
(54, 19, 20, 'Gol', NULL, 0),
(55, 19, 20, 'Gol', NULL, 0),
(56, 19, 20, 'Roja', NULL, 1),
(57, 25, 27, 'Gol', NULL, 0),
(58, 26, 27, 'Gol', NULL, 0),
(59, 30, 27, 'Gol', NULL, 0),
(60, 29, 22, 'Amarilla', NULL, 0),
(61, 24, 23, 'Gol', NULL, 0),
(62, 17, 28, 'Gol', NULL, 0),
(63, 18, 28, 'Gol', NULL, 0),
(64, 18, 28, 'Amarilla', NULL, 0),
(65, 30, 29, 'Amarilla', NULL, 0),
(66, 30, 29, 'Amarilla', NULL, 0),
(67, 23, 25, 'Amarilla', NULL, 0),
(68, 18, 30, 'Gol', NULL, 0),
(69, 21, 31, 'Gol', NULL, 0),
(70, 21, 31, 'Gol', NULL, 0),
(71, 26, 31, 'Gol', NULL, 0),
(72, 23, 32, 'Gol', NULL, 0),
(73, 31, 32, 'Gol', NULL, 0),
(74, 31, 33, 'Gol', NULL, 0),
(75, 23, 33, 'Gol', NULL, 0),
(76, 20, 34, 'Gol', NULL, 0),
(77, 20, 34, 'Gol', NULL, 0),
(78, 20, 35, 'Gol', NULL, 0),
(79, 20, 35, 'Gol', NULL, 0),
(80, 22, 37, 'Gol', NULL, 0),
(81, 33, 38, 'Gol', NULL, 0),
(82, 32, 38, 'Gol', NULL, 0),
(83, 17, 39, 'Gol', NULL, 0),
(84, 18, 39, 'Gol', NULL, 0),
(85, 18, 39, 'Gol', NULL, 0),
(86, 17, 39, 'Amarilla', NULL, 0),
(87, 24, 40, 'Gol', NULL, 0),
(88, 19, 40, 'Gol', NULL, 0),
(89, 20, 40, 'Gol', NULL, 0),
(90, 20, 44, 'Roja', NULL, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `jugador`
--

CREATE TABLE `jugador` (
  `id_jugador` int(11) NOT NULL,
  `fk_id_equipo` int(11) DEFAULT NULL,
  `nombre_jugador` varchar(100) NOT NULL,
  `dorsal` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `jugador`
--

INSERT INTO `jugador` (`id_jugador`, `fk_id_equipo`, `nombre_jugador`, `dorsal`) VALUES
(1, 1, 'JUGADOR AMARILLO 1 ', 4),
(2, 1, 'JUGADOR AMARILLO 2', 7),
(3, 2, 'JUGADOR ROJO 1', 11),
(4, 2, 'JUGADIR ROJO 2', 9),
(5, 3, 'JUGADOR CELESTE 1', 3),
(6, 3, 'JUGADOR CELESTE 2', 16),
(7, 4, 'JUGADOR AZUL 1', 7),
(8, 4, 'JUGADOR AZUL 2', 19),
(9, 5, 'JUGADOR BLANCO 1', 2),
(10, 5, 'JUGADOR BLANCO 2', 22),
(11, 6, 'JUGADOR NEGRO 1', 18),
(12, 6, 'JUGADOR NEGRO 2', 1),
(13, 7, 'JUGADOR GRIS 1', 12),
(14, 7, 'JUGADOR GRIS 2', 5),
(15, 8, 'JUGADOR VIOLETA 1', 3),
(16, 8, 'JUGADOR VIOLETA 2', 17),
(17, 9, 'JUGADOR BOCA 1', 2),
(18, 9, 'JUGADOR BOCA 2', 4),
(19, 10, 'JUGADOR RIVER 1', 11),
(20, 10, 'JUGADOR RIVER 2', 6),
(21, 11, 'JUGADOR RACING 1', 7),
(22, 11, 'JUGADOR RACING 2', 5),
(23, 12, 'JUGADOR INDEPENDIENTE 1', 2),
(24, 12, 'JUGADOR INDEPENDIENTE 2', 17),
(25, 13, 'JUGADOR SAN LORENZO 1', 12),
(26, 13, 'JUGADOR SAN LORENZO 2', 2),
(28, 14, 'JUGADOR BELGRANO 1', 5),
(29, 14, 'JUGADOR BELGRANO 2', 9),
(30, 15, 'JUGADOR TALLERES 1', 16),
(31, 15, 'JUGADOR TALLERES 2 ', 12),
(32, 16, 'JUGADOR ATLETICO 1', 7),
(33, 16, 'JUGADOR ATLETICO 2', 3);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `partido`
--

CREATE TABLE `partido` (
  `id_partido` int(11) NOT NULL,
  `fk_id_torneo` int(11) DEFAULT NULL,
  `nro_fecha` int(11) DEFAULT 1,
  `id_equipo_l` int(11) DEFAULT NULL,
  `id_equipo_v` int(11) DEFAULT NULL,
  `goles_l` int(11) DEFAULT NULL,
  `goles_v` int(11) DEFAULT NULL,
  `estado` varchar(20) DEFAULT 'Pendiente',
  `penales_l` int(11) DEFAULT NULL,
  `penales_v` int(11) DEFAULT NULL,
  `fk_id_cancha` int(11) DEFAULT NULL,
  `horario` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `partido`
--

INSERT INTO `partido` (`id_partido`, `fk_id_torneo`, `nro_fecha`, `id_equipo_l`, `id_equipo_v`, `goles_l`, `goles_v`, `estado`, `penales_l`, `penales_v`, `fk_id_cancha`, `horario`) VALUES
(1, 1, 1, 1, 2, 2, 0, 'Finalizado', NULL, NULL, 1, 'SABADO  03-01-26  15:30 HS'),
(2, 1, 1, 6, 7, 3, 1, 'Finalizado', NULL, NULL, 3, 'SABADO  03-01-26  17:30 HS'),
(3, 1, 2, 1, 6, 3, 0, 'Finalizado', NULL, NULL, 2, 'SABADO 3-01-26 13:30'),
(4, 1, 2, 2, 7, 1, 1, 'Finalizado', NULL, NULL, 2, 'SABADO 3-01-26 15:30'),
(5, 1, 3, 1, 7, 1, 0, 'Finalizado', NULL, NULL, 1, 'SABADO 3-01-26 13:30'),
(6, 1, 3, 2, 6, 0, 0, 'Finalizado', NULL, NULL, 1, 'SABADO 3-01-26 13:30'),
(7, 1, 1, 3, 4, 1, 1, 'Finalizado', NULL, NULL, 2, 'SABADO  03-01-26  14:30 HS'),
(8, 1, 1, 5, 8, 0, 2, 'Finalizado', NULL, NULL, 3, 'SABADO  03-01-26  15:30 HS'),
(9, 1, 2, 3, 5, 2, 1, 'Finalizado', NULL, NULL, 3, 'SABADO 3-01-26 13:30'),
(10, 1, 2, 4, 8, 2, 4, 'Finalizado', NULL, NULL, 2, 'SABADO 3-01-26  16:30'),
(11, 1, 3, 3, 8, 3, 1, 'Finalizado', NULL, NULL, 2, 'SABADO 3-01-26 13:30'),
(12, 1, 3, 4, 5, 1, 2, 'Finalizado', NULL, NULL, 1, 'SABADO 3-01-26 13:30'),
(13, 1, 10, 1, 4, 1, 1, 'Finalizado', 5, 4, 2, 'SABADO 12-01-26 13:30'),
(14, 1, 10, 6, 5, 2, 0, 'Finalizado', NULL, NULL, 3, 'SABADO 12-01-26 14:30'),
(15, 1, 10, 2, 8, 2, 1, 'Finalizado', NULL, NULL, 1, 'SABADO 12-01-26 15:30'),
(16, 1, 10, 7, 3, 1, 3, 'Finalizado', NULL, NULL, 2, 'SABADO 12-01-26 16:30'),
(17, 1, 20, 1, 6, 1, 0, 'Finalizado', NULL, NULL, 2, 'SABADO 17-01-26 13:30'),
(18, 1, 20, 2, 3, 1, 0, 'Finalizado', NULL, NULL, 3, 'SABADO 17-01-26 14:30'),
(19, 1, 30, 1, 2, 0, 1, 'Finalizado', NULL, NULL, 1, 'SABADO 27-01-26 15:30'),
(20, 2, 1, 10, 12, 2, 0, 'Finalizado', NULL, NULL, 4, 'DOMINGO 12/02/26 15:30'),
(21, 2, 1, 14, 16, 0, 0, 'Finalizado', NULL, NULL, 5, 'DOMINGO 12/02/26 15:30'),
(22, 2, 2, 10, 14, 0, 0, 'Finalizado', NULL, NULL, 5, 'DOMINGO 16/03/26 15:30'),
(23, 2, 2, 12, 16, 1, 0, 'Finalizado', NULL, NULL, 6, 'DOMINGO 16/03/26 16:30'),
(24, 2, 3, 10, 16, 0, 0, 'Finalizado', NULL, NULL, 6, 'DOMINGO 16/03/26 14:30'),
(25, 2, 3, 12, 14, 1, 0, 'Finalizado', NULL, NULL, 6, 'DOMINGO 16/03/26 17:30'),
(26, 2, 1, 9, 11, 1, 1, 'Finalizado', NULL, NULL, 6, 'DOMINGO 12/02/26 17:30'),
(27, 2, 1, 13, 15, 3, 1, 'Finalizado', NULL, NULL, 5, 'DOMINGO 12/02/26 14:30'),
(28, 2, 2, 9, 13, 2, 0, 'Finalizado', NULL, NULL, 6, 'DOMINGO 16/03/26 17:30'),
(29, 2, 2, 11, 15, 0, 1, 'Finalizado', NULL, NULL, 4, 'DOMINGO 16/03/26 14:30'),
(30, 2, 3, 9, 15, 1, 0, 'Finalizado', NULL, NULL, 4, 'DOMINGO 16/03/26 16:30'),
(31, 2, 3, 11, 13, 2, 1, 'Finalizado', NULL, NULL, 6, 'DOMINGO 16/03/26 16:30'),
(32, 2, 10, 12, 15, 1, 1, 'Finalizado', NULL, NULL, 6, 'DOMINGO 26/03/26 15:30'),
(33, 2, 10, 15, 12, 1, 1, 'Finalizado', 5, 4, 5, 'DOMINGO 16/03/26 15:30'),
(34, 2, 10, 10, 13, 2, 0, 'Finalizado', NULL, NULL, 1, 'DOMINGO 16/03/26 14:30'),
(35, 2, 10, 13, 10, 0, 2, 'Finalizado', NULL, NULL, 1, 'DOMINGO 16/03/26 17:30'),
(36, 2, 10, 14, 11, 1, 0, 'Finalizado', NULL, NULL, 1, 'DOMINGO 16/03/26 13:30'),
(37, 2, 10, 11, 14, 0, 1, 'Finalizado', NULL, NULL, 1, 'DOMINGO 16/03/26 14:30'),
(38, 2, 10, 16, 9, 2, 0, 'Finalizado', NULL, NULL, 5, 'DOMINGO 16/03/26 16:30'),
(39, 2, 10, 9, 16, 3, 0, 'Finalizado', NULL, NULL, 1, 'DOMINGO 16/03/26 16:30'),
(40, 2, 20, 12, 10, 1, 2, 'Finalizado', NULL, NULL, 5, 'DOMINGO 7/03/26 15:30'),
(41, 2, 20, 10, 12, 0, 0, 'Finalizado', NULL, NULL, 6, 'DOMINGO 7/03/26 17:30'),
(42, 2, 20, 14, 9, 0, 0, 'Finalizado', NULL, NULL, 4, 'DOMINGO 16/03/26 15:30'),
(43, 2, 20, 9, 14, 1, 0, 'Finalizado', NULL, NULL, 6, 'DOMINGO 16/03/26 17:30'),
(44, 2, 30, 10, 9, 0, 1, 'Finalizado', NULL, NULL, 6, 'DOMINGO 01/04/26 15:30');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `sede`
--

CREATE TABLE `sede` (
  `id_sede` int(11) NOT NULL,
  `nombre_sede` varchar(100) NOT NULL,
  `direccion` varchar(200) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `sede`
--

INSERT INTO `sede` (`id_sede`, `nombre_sede`, `direccion`) VALUES
(1, 'PERON', NULL),
(2, 'ACONQUIJA', NULL);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `torneo`
--

CREATE TABLE `torneo` (
  `id_torneo` int(11) NOT NULL,
  `nombre_torneo` varchar(100) NOT NULL,
  `modalidad` varchar(50) NOT NULL,
  `estado` varchar(20) DEFAULT 'Configuración'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `torneo`
--

INSERT INTO `torneo` (`id_torneo`, `nombre_torneo`, `modalidad`, `estado`) VALUES
(1, 'Torneo 1 (ida)', 'Mundial (8 equipos)', 'Configuración'),
(2, 'TORNEO 2  ( IDA Y VUELTA)', 'Mundial (8 equipos)', 'Configuración');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario`
--

CREATE TABLE `usuario` (
  `id_usuario` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `email` varchar(150) DEFAULT NULL,
  `rol` enum('Organizador','Usuario') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuario`
--

INSERT INTO `usuario` (`id_usuario`, `username`, `password`, `email`, `rol`) VALUES
(5, 'organizador1', '1234', 'josefinarw22@gmail.com', 'Organizador'),
(7, 'organizador2', '1234', 'jo@gmail.com', 'Organizador'),
(10, 'JUGADOR1', '1234', 'Jugador1@gmail.com', ''),
(11, 'JUGADOR2', '1234', 'Jugador2@gmail.com', '');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `cancha`
--
ALTER TABLE `cancha`
  ADD PRIMARY KEY (`id_cancha`),
  ADD KEY `fk_id_sede` (`fk_id_sede`);

--
-- Indices de la tabla `equipo`
--
ALTER TABLE `equipo`
  ADD PRIMARY KEY (`id_equipo`),
  ADD KEY `fk_id_torneo` (`fk_id_torneo`);

--
-- Indices de la tabla `estadistica_jugador`
--
ALTER TABLE `estadistica_jugador`
  ADD PRIMARY KEY (`id_estadistica`),
  ADD KEY `fk_id_jugador` (`fk_id_jugador`),
  ADD KEY `fk_id_partido` (`fk_id_partido`);

--
-- Indices de la tabla `jugador`
--
ALTER TABLE `jugador`
  ADD PRIMARY KEY (`id_jugador`),
  ADD KEY `fk_id_equipo` (`fk_id_equipo`);

--
-- Indices de la tabla `partido`
--
ALTER TABLE `partido`
  ADD PRIMARY KEY (`id_partido`),
  ADD KEY `fk_id_torneo` (`fk_id_torneo`),
  ADD KEY `id_equipo_l` (`id_equipo_l`),
  ADD KEY `id_equipo_v` (`id_equipo_v`),
  ADD KEY `fk_id_cancha` (`fk_id_cancha`);

--
-- Indices de la tabla `sede`
--
ALTER TABLE `sede`
  ADD PRIMARY KEY (`id_sede`);

--
-- Indices de la tabla `torneo`
--
ALTER TABLE `torneo`
  ADD PRIMARY KEY (`id_torneo`);

--
-- Indices de la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`id_usuario`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `cancha`
--
ALTER TABLE `cancha`
  MODIFY `id_cancha` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `equipo`
--
ALTER TABLE `equipo`
  MODIFY `id_equipo` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT de la tabla `estadistica_jugador`
--
ALTER TABLE `estadistica_jugador`
  MODIFY `id_estadistica` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=91;

--
-- AUTO_INCREMENT de la tabla `jugador`
--
ALTER TABLE `jugador`
  MODIFY `id_jugador` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=34;

--
-- AUTO_INCREMENT de la tabla `partido`
--
ALTER TABLE `partido`
  MODIFY `id_partido` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=45;

--
-- AUTO_INCREMENT de la tabla `sede`
--
ALTER TABLE `sede`
  MODIFY `id_sede` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `torneo`
--
ALTER TABLE `torneo`
  MODIFY `id_torneo` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `usuario`
--
ALTER TABLE `usuario`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `cancha`
--
ALTER TABLE `cancha`
  ADD CONSTRAINT `cancha_ibfk_1` FOREIGN KEY (`fk_id_sede`) REFERENCES `sede` (`id_sede`) ON DELETE CASCADE;

--
-- Filtros para la tabla `equipo`
--
ALTER TABLE `equipo`
  ADD CONSTRAINT `equipo_ibfk_1` FOREIGN KEY (`fk_id_torneo`) REFERENCES `torneo` (`id_torneo`) ON DELETE CASCADE;

--
-- Filtros para la tabla `estadistica_jugador`
--
ALTER TABLE `estadistica_jugador`
  ADD CONSTRAINT `estadistica_jugador_ibfk_1` FOREIGN KEY (`fk_id_jugador`) REFERENCES `jugador` (`id_jugador`) ON DELETE CASCADE,
  ADD CONSTRAINT `estadistica_jugador_ibfk_2` FOREIGN KEY (`fk_id_partido`) REFERENCES `partido` (`id_partido`) ON DELETE CASCADE;

--
-- Filtros para la tabla `jugador`
--
ALTER TABLE `jugador`
  ADD CONSTRAINT `jugador_ibfk_1` FOREIGN KEY (`fk_id_equipo`) REFERENCES `equipo` (`id_equipo`) ON DELETE CASCADE;

--
-- Filtros para la tabla `partido`
--
ALTER TABLE `partido`
  ADD CONSTRAINT `partido_ibfk_1` FOREIGN KEY (`fk_id_torneo`) REFERENCES `torneo` (`id_torneo`) ON DELETE CASCADE,
  ADD CONSTRAINT `partido_ibfk_2` FOREIGN KEY (`id_equipo_l`) REFERENCES `equipo` (`id_equipo`) ON DELETE CASCADE,
  ADD CONSTRAINT `partido_ibfk_3` FOREIGN KEY (`id_equipo_v`) REFERENCES `equipo` (`id_equipo`) ON DELETE CASCADE,
  ADD CONSTRAINT `partido_ibfk_4` FOREIGN KEY (`fk_id_cancha`) REFERENCES `cancha` (`id_cancha`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
