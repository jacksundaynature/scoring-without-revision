# 文脈効果(context.py、較正 anchor)

設定: {"n_perm": 10000, "n_null": 2000, "n_gamma": 500, "gammas": [-0.5, -0.45, -0.4, -0.35, -0.3, -0.25, -0.2, -0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5], "seed_perm": 20261240, "seed_null": 20261231, "seed_gamma": 20261232}

- {'statistic': 'beta_J', 'observed': '-0.0587', 'model_null_mean': '-0.1158', 'model_null_sd': '0.0311', 'diff_from_model': '0.0571', 'p_model': '0.0710', 'p_model_holm2': '0.1419', 'p_model_mcse': '0.0083', 'perm_mean': '-0.1163', 'perm_sd': '0.0325', 'p_perm': '0.0760'}
- {'statistic': 'beta_C', 'observed': '-0.1084', 'model_null_mean': '-0.1074', 'model_null_sd': '0.0690', 'diff_from_model': '-0.0010', 'p_model': '0.9865', 'p_model_holm2': '0.9865', 'p_model_mcse': '0.0224', 'perm_mean': '-0.1189', 'perm_sd': '0.0703', 'p_perm': '0.8599'}
[own] beta_J: 観測値が模擬の 95% 中央区間に入る γ の格子点: [-0.15, -0.1, -0.05, 0.0]
[own] beta_C: 観測値が模擬の 95% 中央区間に入る γ の格子点: [-0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15, 0.2]
[common] beta_J: 観測値が模擬の 95% 中央区間に入る γ の格子点: [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]
[common] beta_C: 観測値が模擬の 95% 中央区間に入る γ の格子点: [-0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15, 0.2]
p_J_model: p<.05 の大会 4/21、最小 0.0060、Holm 後の最小 0.1260
p_J_perm: p<.05 の大会 1/21、最小 0.0496、Holm 後の最小 1.0000
p_C_model: p<.05 の大会 0/21、最小 0.0740、Holm 後の最小 1.0000
p_C_perm: p<.05 の大会 0/21、最小 0.1060、Holm 後の最小 1.0000
- {'statistic': 'beta_J', 'contests_outside_central95': 4, 'null_mean_count': '1.050', 'p_count': '0.0140', 'dispersion_sum_z2': '35.296', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.0210'}
- {'statistic': 'beta_C', 'contests_outside_central95': 0, 'null_mean_count': '1.050', 'p_count': '1.0000', 'dispersion_sum_z2': '18.142', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.6432'}
- {'statistic': 'beta_J_vs_permutation', 'contests_outside_central95': 1, 'null_mean_count': '1.050', 'p_count': '0.6574', 'dispersion_sum_z2': '28.079', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.1282'}
- {'statistic': 'beta_C_vs_permutation', 'contests_outside_central95': 0, 'null_mean_count': '1.050', 'p_count': '1.0000', 'dispersion_sum_z2': '17.872', 'null_mean_dispersion': '21.000', 'p_dispersion': '0.6795'}
- {'kind': 'own', 'gamma': 0.25, 'statistic': 'beta_J', 'mean': '-0.2418', 'power_pooled': '0.9960', 'rejections': '498/500', 'wilson95': '0.9855-0.9989', 'per_contest_rate': '0.1467'}
- {'kind': 'own', 'gamma': 0.25, 'statistic': 'beta_C', 'mean': '-0.2392', 'power_pooled': '0.5000', 'rejections': '250/500', 'wilson95': '0.4563-0.5437', 'per_contest_rate': '0.0670'}
- {'kind': 'own', 'gamma': 0.5, 'statistic': 'beta_J', 'mean': '-0.3134', 'power_pooled': '1.0000', 'rejections': '500/500', 'wilson95': '0.9924-1.0000', 'per_contest_rate': '0.3044'}
- {'kind': 'own', 'gamma': 0.5, 'statistic': 'beta_C', 'mean': '-0.3294', 'power_pooled': '0.9280', 'rejections': '464/500', 'wilson95': '0.9019-0.9475', 'per_contest_rate': '0.0947'}
- {'kind': 'mixed', 'gamma': 0.25, 'statistic': 'beta_J', 'mean': '-0.0989', 'power_pooled': '0.0620', 'rejections': '31/500', 'wilson95': '0.0440-0.0867', 'per_contest_rate': '0.0435'}
- {'kind': 'mixed', 'gamma': 0.25, 'statistic': 'beta_C', 'mean': '-0.0901', 'power_pooled': '0.0480', 'rejections': '24/500', 'wilson95': '0.0325-0.0704', 'per_contest_rate': '0.0442'}
- {'kind': 'mixed', 'gamma': 0.5, 'statistic': 'beta_J', 'mean': '-0.1100', 'power_pooled': '0.0260', 'rejections': '13/500', 'wilson95': '0.0153-0.0440', 'per_contest_rate': '0.0328'}
- {'kind': 'mixed', 'gamma': 0.5, 'statistic': 'beta_C', 'mean': '0.0101', 'power_pooled': '0.4440', 'rejections': '222/500', 'wilson95': '0.4010-0.4878', 'per_contest_rate': '0.0402'}
- {'kind': 'common', 'gamma': 0.25, 'statistic': 'beta_J', 'mean': '-0.1042', 'power_pooled': '0.0580', 'rejections': '29/500', 'wilson95': '0.0407-0.0821', 'per_contest_rate': '0.0573'}
- {'kind': 'common', 'gamma': 0.25, 'statistic': 'beta_C', 'mean': '-0.2470', 'power_pooled': '0.5380', 'rejections': '269/500', 'wilson95': '0.4942-0.5812', 'per_contest_rate': '0.0730'}
- {'kind': 'common', 'gamma': 0.5, 'statistic': 'beta_J', 'mean': '-0.0986', 'power_pooled': '0.0880', 'rejections': '44/500', 'wilson95': '0.0662-0.1161', 'per_contest_rate': '0.0576'}
- {'kind': 'common', 'gamma': 0.5, 'statistic': 'beta_C', 'mean': '-0.3288', 'power_pooled': '0.9160', 'rejections': '458/500', 'wilson95': '0.8884-0.9373', 'per_contest_rate': '0.0987'}
