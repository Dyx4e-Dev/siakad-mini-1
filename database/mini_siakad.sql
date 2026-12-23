-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 23, 2026 at 04:10 PM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `mini_siakad`
--

-- --------------------------------------------------------

--
-- Table structure for table `dosen`
--

CREATE TABLE `dosen` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `user_id` bigint(20) UNSIGNED NOT NULL,
  `nidn` varchar(20) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `prodi` varchar(100) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dosen`
--

INSERT INTO `dosen` (`id`, `user_id`, `nidn`, `nama`, `prodi`, `created_at`) VALUES
(1, 2, '0012345601', 'Dr. Andi Saputra, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
(2, 3, '0012345602', 'Siti Rahmawati, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
(3, 4, '0012345603', 'Budi Santoso, M.T', 'Teknik Informatika', '2026-12-23 14:24:45'),
(4, 5, '0012345604', 'Dewi Anggraini, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
(5, 6, '0012345605', 'Rizky Pratama, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
(6, 7, '0012345606', 'Agus Setiawan, M.T', 'Teknik Informatika', '2026-12-23 14:24:45'),
(7, 8, '0012345607', 'Rina Marlina, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45');

-- --------------------------------------------------------

--
-- Table structure for table `jadwal`
--

CREATE TABLE `jadwal` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `kelas_id` bigint(20) UNSIGNED NOT NULL,
  `hari` enum('Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu') NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL,
  `ruangan` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `jadwal`
--

INSERT INTO `jadwal` (`id`, `kelas_id`, `hari`, `jam_mulai`, `jam_selesai`, `ruangan`) VALUES
(1, 1, 'Senin', '08:00:00', '10:30:00', 'C301'),
(2, 2, 'Senin', '10:30:00', '13:00:00', 'C104'),
(3, 3, 'Selasa', '08:00:00', '10:30:00', 'C103'),
(4, 4, 'Selasa', '10:30:00', '13:00:00', 'C303'),
(5, 5, 'Rabu', '08:00:00', '10:30:00', 'C301'),
(6, 6, 'Kamis', '08:00:00', '10:30:00', 'C203'),
(7, 7, 'Jumat', '08:00:00', '10:30:00', 'C202');

-- --------------------------------------------------------

--
-- Table structure for table `kelas_kuliah`
--

CREATE TABLE `kelas_kuliah` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `kode_kelas` varchar(20) NOT NULL,
  `mata_kuliah_id` bigint(20) UNSIGNED NOT NULL,
  `dosen_id` bigint(20) UNSIGNED NOT NULL,
  `nama_kelas` varchar(30) NOT NULL,
  `semester` enum('Ganjil','Genap','Pendek') NOT NULL,
  `tahun_ajaran` varchar(9) NOT NULL,
  `kapasitas` smallint(5) UNSIGNED NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `kelas_kuliah`
--

INSERT INTO `kelas_kuliah` (`id`, `kode_kelas`, `mata_kuliah_id`, `dosen_id`, `nama_kelas`, `semester`, `tahun_ajaran`, `kapasitas`, `created_at`) VALUES
(1, 'KLS001', 1, 1, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
(2, 'KLS002', 2, 2, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
(3, 'KLS003', 3, 3, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
(4, 'KLS004', 4, 4, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
(5, 'KLS005', 5, 5, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
(6, 'KLS006', 6, 6, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
(7, 'KLS007', 7, 7, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30');

-- --------------------------------------------------------

--
-- Table structure for table `krs`
--

CREATE TABLE `krs` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `mahasiswa_id` bigint(20) UNSIGNED NOT NULL,
  `kelas_id` bigint(20) UNSIGNED NOT NULL,
  `tanggal_pengambilan` datetime NOT NULL DEFAULT current_timestamp(),
  `status` enum('diambil','batal') NOT NULL DEFAULT 'diambil'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `krs`
--

INSERT INTO `krs` (`id`, `mahasiswa_id`, `kelas_id`, `tanggal_pengambilan`, `status`) VALUES
(1, 1, 1, '2026-12-23 21:45:11', 'diambil'),
(2, 1, 2, '2026-12-23 21:45:11', 'diambil'),
(3, 1, 3, '2026-12-23 21:45:11', 'diambil'),
(4, 1, 4, '2026-12-23 21:45:11', 'diambil'),
(5, 1, 5, '2026-12-23 21:45:11', 'diambil'),
(6, 1, 6, '2026-12-23 21:45:11', 'diambil'),
(7, 1, 7, '2026-12-23 21:45:11', 'diambil'),
(8, 2, 1, '2026-12-23 21:45:11', 'diambil'),
(9, 2, 2, '2026-12-23 21:45:11', 'diambil'),
(10, 2, 3, '2026-12-23 21:45:11', 'diambil'),
(11, 2, 4, '2026-12-23 21:45:11', 'diambil'),
(12, 2, 5, '2026-12-23 21:45:11', 'diambil'),
(13, 2, 6, '2026-12-23 21:45:11', 'diambil'),
(14, 2, 7, '2026-12-23 21:45:11', 'diambil'),
(15, 3, 1, '2026-12-23 21:45:11', 'diambil'),
(16, 3, 2, '2026-12-23 21:45:11', 'diambil'),
(17, 3, 3, '2026-12-23 21:45:11', 'diambil'),
(18, 3, 4, '2026-12-23 21:45:11', 'diambil'),
(19, 3, 5, '2026-12-23 21:45:11', 'diambil'),
(20, 3, 6, '2026-12-23 21:45:11', 'diambil'),
(21, 3, 7, '2026-12-23 21:45:11', 'diambil'),
(22, 4, 1, '2026-12-23 21:45:11', 'diambil'),
(23, 4, 2, '2026-12-23 21:45:11', 'diambil'),
(24, 4, 3, '2026-12-23 21:45:11', 'diambil'),
(25, 4, 4, '2026-12-23 21:45:11', 'diambil'),
(26, 4, 5, '2026-12-23 21:45:11', 'diambil'),
(27, 4, 6, '2026-12-23 21:45:11', 'diambil'),
(28, 4, 7, '2026-12-23 21:45:11', 'diambil'),
(29, 5, 1, '2026-12-23 21:45:11', 'diambil'),
(30, 5, 2, '2026-12-23 21:45:11', 'diambil'),
(31, 5, 3, '2026-12-23 21:45:11', 'diambil'),
(32, 5, 4, '2026-12-23 21:45:11', 'diambil'),
(33, 5, 5, '2026-12-23 21:45:11', 'diambil'),
(34, 5, 6, '2026-12-23 21:45:11', 'diambil'),
(35, 5, 7, '2026-12-23 21:45:11', 'diambil');

-- --------------------------------------------------------

--
-- Table structure for table `mahasiswa`
--

CREATE TABLE `mahasiswa` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `user_id` bigint(20) UNSIGNED NOT NULL,
  `nim` varchar(20) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `prodi` varchar(100) NOT NULL,
  `angkatan` year(4) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `mahasiswa`
--

INSERT INTO `mahasiswa` (`id`, `user_id`, `nim`, `nama`, `prodi`, `angkatan`, `created_at`) VALUES
(1, 9, '25552011148', 'Dika pida ismail', 'Teknik Informatika', '2025', '2026-12-23 14:44:53'),
(2, 10, '25552011116', 'Muhammad Luthfi Afandi', 'Teknik Informatika', '2025', '2026-12-23 14:44:53'),
(3, 11, '25552011115', 'Muhammad Rafly AL Bukhari', 'Teknik Informatika', '2025', '2026-12-23 14:44:53'),
(4, 12, '25552011123', 'Mochammad Rochiim Tri Rabani', 'Teknik Informatika', '2025', '2026-12-23 14:44:53'),
(5, 13, ' 25552011098', 'Sindi Aulia', 'Teknik Informatika', '2025', '2026-12-23 14:44:53');

-- --------------------------------------------------------

--
-- Table structure for table `mata_kuliah`
--

CREATE TABLE `mata_kuliah` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `kode_mk` varchar(20) NOT NULL,
  `nama_mk` varchar(120) NOT NULL,
  `sks` tinyint(3) UNSIGNED NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `mata_kuliah`
--

INSERT INTO `mata_kuliah` (`id`, `kode_mk`, `nama_mk`, `sks`, `created_at`) VALUES
(1, 'MK001', 'Algoritma dan Pemrograman', 3, '2026-12-23 14:35:11'),
(2, 'MK002', 'Basis Data', 3, '2026-12-23 14:35:11'),
(3, 'MK003', 'Pemrograman Web', 3, '2026-12-23 14:35:11'),
(4, 'MK004', 'Struktur Data', 3, '2026-12-23 14:35:11'),
(5, 'MK005', 'Matematika Diskrit', 3, '2026-12-23 14:35:11'),
(6, 'MK006', 'Sistem Operasi', 3, '2026-12-23 14:35:11'),
(7, 'MK007', 'Jaringan Komputer', 4, '2026-12-23 14:35:11');

-- --------------------------------------------------------

--
-- Table structure for table `nilai`
--

CREATE TABLE `nilai` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `krs_id` bigint(20) UNSIGNED NOT NULL,
  `kehadiran` decimal(5,2) NOT NULL DEFAULT 0.00,
  `tugas` decimal(5,2) NOT NULL DEFAULT 0.00,
  `uts` decimal(5,2) NOT NULL DEFAULT 0.00,
  `uas` decimal(5,2) NOT NULL DEFAULT 0.00,
  `nilai_akhir` decimal(5,2) NOT NULL DEFAULT 0.00,
  `nilai_huruf` char(1) DEFAULT NULL,
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `nilai`
--

INSERT INTO `nilai` (`id`, `krs_id`, `kehadiran`, `tugas`, `uts`, `uas`, `nilai_akhir`, `nilai_huruf`, `updated_at`) VALUES
(1, 1, 95.00, 90.00, 90.00, 95.00, 92.00, 'A', '2026-12-23 14:57:07'),
(2, 2, 90.00, 85.00, 80.00, 85.00, 85.00, 'A', '2026-12-23 14:57:07'),
(3, 3, 85.00, 80.00, 75.00, 80.00, 80.00, 'B', '2026-12-23 14:57:07'),
(4, 4, 75.00, 70.00, 65.00, 70.00, 70.00, 'C', '2026-12-23 14:57:07'),
(5, 5, 60.00, 55.00, 50.00, 55.00, 55.00, 'D', '2026-12-23 14:57:07'),
(6, 6, 95.00, 90.00, 90.00, 95.00, 92.00, 'A', '2026-12-23 14:57:07'),
(7, 7, 40.00, 45.00, 35.00, 40.00, 40.00, 'E', '2026-12-23 14:57:07'),
(8, 8, 90.00, 85.00, 80.00, 85.00, 85.00, 'A', '2026-12-23 14:57:07'),
(9, 9, 85.00, 80.00, 75.00, 80.00, 80.00, 'B', '2026-12-23 14:57:07'),
(10, 10, 80.00, 75.00, 70.00, 75.00, 75.00, 'B', '2026-12-23 14:57:07'),
(11, 11, 75.00, 70.00, 65.00, 70.00, 70.00, 'C', '2026-12-23 14:57:07'),
(12, 12, 65.00, 60.00, 55.00, 60.00, 60.00, 'D', '2026-12-23 14:57:07'),
(13, 13, 90.00, 85.00, 80.00, 85.00, 85.00, 'A', '2026-12-23 14:57:07'),
(14, 14, 45.00, 40.00, 35.00, 40.00, 40.00, 'E', '2026-12-23 14:57:07'),
(15, 15, 85.00, 80.00, 75.00, 80.00, 80.00, 'B', '2026-12-23 14:57:07'),
(16, 16, 90.00, 85.00, 80.00, 85.00, 85.00, 'A', '2026-12-23 14:57:07'),
(17, 17, 75.00, 70.00, 65.00, 70.00, 70.00, 'C', '2026-12-23 14:57:07'),
(18, 18, 60.00, 55.00, 50.00, 55.00, 55.00, 'D', '2026-12-23 14:57:07'),
(19, 19, 40.00, 45.00, 35.00, 40.00, 40.00, 'E', '2026-12-23 14:57:07'),
(20, 20, 95.00, 90.00, 90.00, 95.00, 92.00, 'A', '2026-12-23 14:57:07'),
(21, 21, 80.00, 75.00, 70.00, 75.00, 75.00, 'B', '2026-12-23 14:57:07'),
(22, 22, 75.00, 70.00, 65.00, 70.00, 70.00, 'C', '2026-12-23 14:57:07'),
(23, 23, 85.00, 80.00, 75.00, 80.00, 80.00, 'B', '2026-12-23 14:57:07'),
(24, 24, 90.00, 85.00, 80.00, 85.00, 85.00, 'A', '2026-12-23 14:57:07'),
(25, 25, 55.00, 50.00, 45.00, 50.00, 50.00, 'D', '2026-12-23 14:57:07'),
(26, 26, 45.00, 40.00, 35.00, 40.00, 40.00, 'E', '2026-12-23 14:57:07'),
(27, 27, 80.00, 75.00, 70.00, 75.00, 75.00, 'B', '2026-12-23 14:57:07'),
(28, 28, 95.00, 90.00, 90.00, 95.00, 92.00, 'A', '2026-12-23 14:57:07'),
(29, 29, 60.00, 55.00, 50.00, 55.00, 55.00, 'D', '2026-12-23 14:57:07'),
(30, 30, 75.00, 70.00, 65.00, 70.00, 70.00, 'C', '2026-12-23 14:57:07'),
(31, 31, 85.00, 80.00, 75.00, 80.00, 80.00, 'B', '2026-12-23 14:57:07'),
(32, 32, 90.00, 85.00, 80.00, 85.00, 85.00, 'A', '2026-12-23 14:57:07'),
(33, 33, 40.00, 45.00, 35.00, 40.00, 40.00, 'E', '2026-12-23 14:57:07'),
(34, 34, 95.00, 90.00, 90.00, 95.00, 92.00, 'A', '2026-12-23 14:57:07'),
(35, 35, 80.00, 75.00, 70.00, 75.00, 75.00, 'B', '2026-12-23 14:57:07');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` enum('admin','dosen','mahasiswa') NOT NULL,
  `is_active` tinyint(1) NOT NULL DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password_hash`, `role`, `is_active`, `created_at`, `updated_at`) VALUES
(1, 'admin', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'admin', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(2, 'dosen01', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(3, 'dosen02', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(4, 'dosen03', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(5, 'dosen04', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(6, 'dosen05', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(7, 'dosen06', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(8, 'dosen07', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(9, 'mhs001', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(10, 'mhs002', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(11, 'mhs003', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(12, 'mhs004', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
(13, 'mhs005', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `dosen`
--
ALTER TABLE `dosen`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`),
  ADD UNIQUE KEY `nidn` (`nidn`);

--
-- Indexes for table `jadwal`
--
ALTER TABLE `jadwal`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_jadwal_kelas` (`kelas_id`),
  ADD KEY `idx_jadwal_hari_jam` (`hari`,`jam_mulai`,`jam_selesai`);

--
-- Indexes for table `kelas_kuliah`
--
ALTER TABLE `kelas_kuliah`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_kelas_periode` (`kode_kelas`,`semester`,`tahun_ajaran`),
  ADD KEY `fk_kelas_mk` (`mata_kuliah_id`),
  ADD KEY `fk_kelas_dosen` (`dosen_id`);

--
-- Indexes for table `krs`
--
ALTER TABLE `krs`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_krs_mahasiswa_kelas` (`mahasiswa_id`,`kelas_id`),
  ADD KEY `idx_krs_kelas_status` (`kelas_id`,`status`);

--
-- Indexes for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`),
  ADD UNIQUE KEY `nim` (`nim`);

--
-- Indexes for table `mata_kuliah`
--
ALTER TABLE `mata_kuliah`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `kode_mk` (`kode_mk`);

--
-- Indexes for table `nilai`
--
ALTER TABLE `nilai`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `krs_id` (`krs_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `dosen`
--
ALTER TABLE `dosen`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `jadwal`
--
ALTER TABLE `jadwal`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `kelas_kuliah`
--
ALTER TABLE `kelas_kuliah`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `krs`
--
ALTER TABLE `krs`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=36;

--
-- AUTO_INCREMENT for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `mata_kuliah`
--
ALTER TABLE `mata_kuliah`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `nilai`
--
ALTER TABLE `nilai`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=36;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `dosen`
--
ALTER TABLE `dosen`
  ADD CONSTRAINT `fk_dosen_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON UPDATE CASCADE;

--
-- Constraints for table `jadwal`
--
ALTER TABLE `jadwal`
  ADD CONSTRAINT `fk_jadwal_kelas` FOREIGN KEY (`kelas_id`) REFERENCES `kelas_kuliah` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `kelas_kuliah`
--
ALTER TABLE `kelas_kuliah`
  ADD CONSTRAINT `fk_kelas_dosen` FOREIGN KEY (`dosen_id`) REFERENCES `dosen` (`id`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_kelas_mk` FOREIGN KEY (`mata_kuliah_id`) REFERENCES `mata_kuliah` (`id`) ON UPDATE CASCADE;

--
-- Constraints for table `krs`
--
ALTER TABLE `krs`
  ADD CONSTRAINT `fk_krs_kelas` FOREIGN KEY (`kelas_id`) REFERENCES `kelas_kuliah` (`id`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_krs_mahasiswa` FOREIGN KEY (`mahasiswa_id`) REFERENCES `mahasiswa` (`id`) ON UPDATE CASCADE;

--
-- Constraints for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  ADD CONSTRAINT `fk_mahasiswa_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON UPDATE CASCADE;

--
-- Constraints for table `nilai`
--
ALTER TABLE `nilai`
  ADD CONSTRAINT `fk_nilai_krs` FOREIGN KEY (`krs_id`) REFERENCES `krs` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
