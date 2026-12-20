# 文脈効果(context.py、較正 base)

設定: {"n_perm": 10000, "n_null": 2000, "n_gamma": 500, "gammas": [-0.5, -0.45, -0.4, -0.35, -0.3, -0.25, -0.2, -0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5], "seed_perm": 20261240, "seed_null": 20261231, "seed_gamma": 20261232}

- {'statistic': 'beta_J', 'observed': '-0.0587', 'model_null_mean': '-0.1159', 'model_null_sd': '0.0313', 'diff_from_model': '0.0572', 'p_model': '0.0720', 'p_model_holm2': '0.1439', 'p_model_mcse': '0.0083', 'perm_mean': '-0.1163', 'perm_sd': '0.0325', 'p_perm': '0.0760'}
- {'statistic': 'beta_C', 'observed': '-0.1084', 'model_null_mean': '-0.1149', 'model_null_sd': '0.0688', 'diff_from_model': '0.0065', 'p_model': '0.9115', 'p_model_holm2': '0.9115', 'p_model_mcse': '0.0223', 'perm_mean': '-0.1189', 'perm_sd': '0.0703', 'p_perm': '0.8599'}
[own] beta_J: 観測値が模擬の 95% 中央区間に入る γ の格子点: [-0.1, -0.05, 0.0]
[own] beta_C: 観測値が模擬の 95% 中央区間に入る γ の格子点: [-0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15]
[common] beta_J: 観測値が模擬の 95% 中央区間に入る γ の格子点: [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]
[common] beta_C: 観測値が模擬の 95% 中央区間に入る γ の格子点: [-0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15, 0.2]
p_J_model: p<.05 の大会 4/21、最小 0.0040、Holm 後の最小 0.0840
p_J_perm: p<.05 の大会 1/21、最小 0.0496、Holm 後の最小 1.0000
p_C_model: p<.05 の大会 0/21、最小 0.0840、Holm 後の最小 1.0000
p_C_perm: p<.05 の大会 0/21、最小 0.1060、Holm 後の最小 1.0000
- {'statistic': 'beta_J', 'contests_outside_central95': 4, 'null_mean_count': '1.050', 'p_count': '0.0160', 'dispersion_sum_z2': '35.470', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.0170'}
- {'statistic': 'beta_C', 'contests_outside_central95': 0, 'null_mean_count': '1.050', 'p_count': '1.0000', 'dispersion_sum_z2': '18.436', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.6242'}
- {'statistic': 'beta_J_vs_permutation', 'contests_outside_central95': 1, 'null_mean_count': '1.050', 'p_count': '0.6574', 'dispersion_sum_z2': '28.079', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.1282'}
- {'statistic': 'beta_C_vs_permutation', 'contests_outside_central95': 0, 'null_mean_count': '1.050', 'p_count': '1.0000', 'dispersion_sum_z2': '17.872', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.6795'}
- {'kind': 'own', 'gamma': 0.25, 'statistic': 'beta_J', 'mean': '-0.2479', 'power_pooled': '0.9940', 'rejections': '497/500', 'wilson95': '0.9825-0.9980', 'per_contest_rate': '0.1614'}
- {'kind': 'own', 'gamma': 0.25, 'statistic': 'beta_C', 'mean': '-0.2459', 'power_pooled': '0.5020', 'rejections': '251/500', 'wilson95': '0.4583-0.5456', 'per_contest_rate': '0.0668'}
- {'kind': 'own', 'gamma': 0.5, 'statistic': 'beta_J', 'mean': '-0.3206', 'power_pooled': '1.0000', 'rejections': '500/500', 'wilson95': '0.9924-1.0000', 'per_contest_rate': '0.3280'}
- {'kind': 'own', 'gamma': 0.5, 'statistic': 'beta_C', 'mean': '-0.3348', 'power_pooled': '0.9220', 'rejections': '461/500', 'wilson95': '0.8951-0.9424', 'per_contest_rate': '0.0910'}
- {'kind': 'mixed', 'gamma': 0.25, 'statistic': 'beta_J', 'mean': '-0.0945', 'power_pooled': '0.0880', 'rejections': '44/500', 'wilson95': '0.0662-0.1161', 'per_contest_rate': '0.0430'}
- {'kind': 'mixed', 'gamma': 0.25, 'statistic': 'beta_C', 'mean': '-0.0974', 'power_pooled': '0.0580', 'rejections': '29/500', 'wilson95': '0.0407-0.0821', 'per_contest_rate': '0.0455'}
- {'kind': 'mixed', 'gamma': 0.5, 'statistic': 'beta_J', 'mean': '-0.1016', 'power_pooled': '0.0460', 'rejections': '23/500', 'wilson95': '0.0308-0.0681', 'per_contest_rate': '0.0326'}
- {'kind': 'mixed', 'gamma': 0.5, 'statistic': 'beta_C', 'mean': '0.0051', 'power_pooled': '0.4240', 'rejections': '212/500', 'wilson95': '0.3814-0.4677', 'per_contest_rate': '0.0400'}
- {'kind': 'common', 'gamma': 0.25, 'statistic': 'beta_J', 'mean': '-0.1035', 'power_pooled': '0.0420', 'rejections': '21/500', 'wilson95': '0.0276-0.0634', 'per_contest_rate': '0.0563'}
- {'kind': 'common', 'gamma': 0.25, 'statistic': 'beta_C', 'mean': '-0.2526', 'power_pooled': '0.5400', 'rejections': '270/500', 'wilson95': '0.4962-0.5832', 'per_contest_rate': '0.0712'}
- {'kind': 'common', 'gamma': 0.5, 'statistic': 'beta_J', 'mean': '-0.0984', 'power_pooled': '0.0800', 'rejections': '40/500', 'wilson95': '0.0593-0.1071', 'per_contest_rate': '0.0550'}
- {'kind': 'common', 'gamma': 0.5, 'statistic': 'beta_C', 'mean': '-0.3340', 'power_pooled': '0.9120', 'rejections': '456/500', 'wilson95': '0.8839-0.9338', 'per_contest_rate': '0.0949'}
