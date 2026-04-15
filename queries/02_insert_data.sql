-- ================================================
-- STELLAR OBSERVATORY — SAMPLE DATA
-- Author: Sarthak Naikare
-- ================================================

INSERT INTO stellar_observations
(time, obj_id, object_class, alpha, delta,
redshift, u_band, g_band, r_band, i_band, z_band)
VALUES
(NOW() - INTERVAL '30 days', 1001, 'STAR',
135.689, 32.494, 0.0021,
19.2, 18.9, 18.6, 18.4, 18.2),
(NOW() - INTERVAL '25 days', 1002, 'GALAXY',
189.234, -11.560, 0.3521,
21.3, 20.7, 20.1, 19.8, 19.5),
(NOW() - INTERVAL '20 days', 1003, 'QUASAR',
210.456, 54.321, 1.8432,
20.1, 19.5, 18.9, 18.5, 18.1),
(NOW() - INTERVAL '15 days', 1004, 'STAR',
98.765, -45.123, 0.0015,
17.8, 17.5, 17.2, 17.0, 16.8),
(NOW() - INTERVAL '10 days', 1005, 'GALAXY',
302.111, 67.890, 0.5231,
22.1, 21.4, 20.8, 20.3, 19.9),
(NOW() - INTERVAL '5 days', 1006, 'QUASAR',
45.678, 12.345, 2.1234,
19.8, 19.2, 18.7, 18.3, 17.9),
(NOW(), 1007, 'STAR',
178.900, -23.456, 0.0008,
16.5, 16.2, 15.9, 15.7, 15.5);