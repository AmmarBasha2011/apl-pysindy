"""مولّد تلقائياً — مكتبة pysindy لـ APL.

مكتبة pysindy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysindy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSINDY_FUNCS = {
    "بيسيندي_ديبتيم_SIN_دي_موديل": "pysindy.deeptime.SINDyModel",
    "بيسيندي_ديبتيم_SIN_دي_موديل_انسخ": "pysindy.deeptime.SINDyModel.copy",
    "بيسيندي_ديبتيم_SIN_دي_موديل_ضبط_بريديكت_ريكويست": "pysindy.deeptime.SINDyModel.set_predict_request",
    "بيسيندي_ديبتيم_SIN_دي_موديل_ضبط_سكور_ريكويست": "pysindy.deeptime.SINDyModel.set_score_request",
    "بيسيندي_ديبتيم_SIN_دي_موديل_ضبط_فيت_ريكويست": "pysindy.deeptime.SINDyModel.set_fit_request",
    "بيسيندي_ديبتيم_SIN_دي_يستيماتور": "pysindy.deeptime.SINDyEstimator",
    "بيسيندي_ديبتيم_SIN_دي_يستيماتور_ضبط_بريديكت_ريكويست": "pysindy.deeptime.SINDyEstimator.set_predict_request",
    "بيسيندي_ديبتيم_SIN_دي_يستيماتور_ضبط_سكور_ريكويست": "pysindy.deeptime.SINDyEstimator.set_score_request",
    "بيسيندي_ديبتيم_SIN_دي_يستيماتور_ضبط_فيت_ريكويست": "pysindy.deeptime.SINDyEstimator.set_fit_request",
    "بيسيندي_ديبتيم_SIN_دي_يستيماتور_فيت": "pysindy.deeptime.SINDyEstimator.fit",
    "بيسيندي_ديبتيم_SIN_دي_يستيماتور_فيتش_موديل": "pysindy.deeptime.SINDyEstimator.fetch_model",
    "بيسيندي_ديفيرينتياتيون_أساس_أساس_ديفيرينتياتيون": "pysindy.differentiation.base.BaseDifferentiation",
    "بيسيندي_ديفيرينتياتيون_سبيكترال_ديريفاتيف_سبيكترال_ديريفاتيف": "pysindy.differentiation.spectral_derivative.SpectralDerivative",
    "بيسيندي_ديفيرينتياتيون_سموثيد_فينيت_فرق_سموثيد_فينيت_فرق": "pysindy.differentiation.smoothed_finite_difference.SmoothedFiniteDifference",
    "بيسيندي_ديفيرينتياتيون_سيندي_ديريفاتيف_SIN_دي_ديريفاتيف": "pysindy.differentiation.sindy_derivative.SINDyDerivative",
    "بيسيندي_ديفيرينتياتيون_سيندي_ديريفاتيف_SIN_دي_ديريفاتيف_جلب_بارامس": "pysindy.differentiation.sindy_derivative.SINDyDerivative.get_params",
    "بيسيندي_ديفيرينتياتيون_سيندي_ديريفاتيف_SIN_دي_ديريفاتيف_ضبط_بارامس": "pysindy.differentiation.sindy_derivative.SINDyDerivative.set_params",
    "بيسيندي_ديفيرينتياتيون_فينيت_فرق_فينيت_فرق": "pysindy.differentiation.finite_difference.FiniteDifference",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري": "pysindy.feature_library.base.BaseFeatureLibrary",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_ترانسفورم": "pysindy.feature_library.base.BaseFeatureLibrary.transform",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_جلب_سباتيال_جريد": "pysindy.feature_library.base.BaseFeatureLibrary.get_spatial_grid",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.base.BaseFeatureLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_ريشاب_سامبليس_إلى_سباتيال_جريد": "pysindy.feature_library.base.BaseFeatureLibrary.reshape_samples_to_spatial_grid",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.base.BaseFeatureLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.base.BaseFeatureLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_فاليدات_ينبوت": "pysindy.feature_library.base.BaseFeatureLibrary.validate_input",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_فيت": "pysindy.feature_library.base.BaseFeatureLibrary.fit",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_كالك_تراجيكتوري": "pysindy.feature_library.base.BaseFeatureLibrary.calc_trajectory",
    "بيسيندي_فيتور_ليبراري_أساس_أساس_فيتور_ليبراري_كوريكت_شاب": "pysindy.feature_library.base.BaseFeatureLibrary.correct_shape",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري": "pysindy.feature_library.base.TensoredLibrary",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري_ترانسفورم": "pysindy.feature_library.base.TensoredLibrary.transform",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.base.TensoredLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.base.TensoredLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.base.TensoredLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري_فيت": "pysindy.feature_library.base.TensoredLibrary.fit",
    "بيسيندي_فيتور_ليبراري_أساس_تينسوريد_ليبراري_كالك_تراجيكتوري": "pysindy.feature_library.base.TensoredLibrary.calc_trajectory",
    "بيسيندي_فيتور_ليبراري_أساس_كس_تسلسل_ور_عنصر": "pysindy.feature_library.base.x_sequence_or_item",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري": "pysindy.feature_library.base.ConcatLibrary",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري_ترانسفورم": "pysindy.feature_library.base.ConcatLibrary.transform",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.base.ConcatLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.base.ConcatLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.base.ConcatLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري_فيت": "pysindy.feature_library.base.ConcatLibrary.fit",
    "بيسيندي_فيتور_ليبراري_أساس_كونكات_ليبراري_كالك_تراجيكتوري": "pysindy.feature_library.base.ConcatLibrary.calc_trajectory",
    "بيسيندي_فيتور_ليبراري_باراميتيريزيد_ليبراري_باراميتيريزيد_ليبراري": "pysindy.feature_library.parameterized_library.ParameterizedLibrary",
    "بيسيندي_فيتور_ليبراري_باراميتيريزيد_ليبراري_باراميتيريزيد_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.parameterized_library.ParameterizedLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_باراميتيريزيد_ليبراري_باراميتيريزيد_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.parameterized_library.ParameterizedLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_باراميتيريزيد_ليبراري_باراميتيريزيد_ليبراري_كالك_تراجيكتوري": "pysindy.feature_library.parameterized_library.ParameterizedLibrary.calc_trajectory",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري": "pysindy.feature_library.pde_library.PDELibrary",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري_ترانسفورم": "pysindy.feature_library.pde_library.PDELibrary.transform",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري_جلب_سباتيال_جريد": "pysindy.feature_library.pde_library.PDELibrary.get_spatial_grid",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.pde_library.PDELibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.pde_library.PDELibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.pde_library.PDELibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_بد_ليبراري_PDE_ليبراري_فيت": "pysindy.feature_library.pde_library.PDELibrary.fit",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري": "pysindy.feature_library.generalized_library.GeneralizedLibrary",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_ترانسفورم": "pysindy.feature_library.generalized_library.GeneralizedLibrary.transform",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_جلب_سباتيال_جريد": "pysindy.feature_library.generalized_library.GeneralizedLibrary.get_spatial_grid",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.generalized_library.GeneralizedLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.generalized_library.GeneralizedLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.generalized_library.GeneralizedLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_فيت": "pysindy.feature_library.generalized_library.GeneralizedLibrary.fit",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_جينيراليزيد_ليبراري_كالك_تراجيكتوري": "pysindy.feature_library.generalized_library.GeneralizedLibrary.calc_trajectory",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_يملك_ضعيف": "pysindy.feature_library.generalized_library.has_weak",
    "بيسيندي_فيتور_ليبراري_جينيراليزيد_ليبراري_يملك_نونويك": "pysindy.feature_library.generalized_library.has_nonweak",
    "بيسيندي_فيتور_ليبراري_سيندي_بي_ليبراري_SIN_دي_PI_ليبراري": "pysindy.feature_library.sindy_pi_library.SINDyPILibrary",
    "بيسيندي_فيتور_ليبراري_سيندي_بي_ليبراري_SIN_دي_PI_ليبراري_ترانسفورم": "pysindy.feature_library.sindy_pi_library.SINDyPILibrary.transform",
    "بيسيندي_فيتور_ليبراري_سيندي_بي_ليبراري_SIN_دي_PI_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.sindy_pi_library.SINDyPILibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_سيندي_بي_ليبراري_SIN_دي_PI_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.sindy_pi_library.SINDyPILibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_سيندي_بي_ليبراري_SIN_دي_PI_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.sindy_pi_library.SINDyPILibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_سيندي_بي_ليبراري_SIN_دي_PI_ليبراري_فيت": "pysindy.feature_library.sindy_pi_library.SINDyPILibrary.fit",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري": "pysindy.feature_library.weak_pde_library.WeakPDELibrary",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_ترانسفورم": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.transform",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_ضبط_بارامس": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.set_params",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_فيت": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.fit",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_كالك_تراجيكتوري": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.calc_trajectory",
    "بيسيندي_فيتور_ليبراري_ضعيف_بد_ليبراري_ضعيف_PDE_ليبراري_كونفيرت_و_دوت_ينتيجرال": "pysindy.feature_library.weak_pde_library.WeakPDELibrary.convert_u_dot_integral",
    "بيسيندي_فيتور_ليبراري_فاورير_ليبراري_فاورير_ليبراري": "pysindy.feature_library.fourier_library.FourierLibrary",
    "بيسيندي_فيتور_ليبراري_فاورير_ليبراري_فاورير_ليبراري_ترانسفورم": "pysindy.feature_library.fourier_library.FourierLibrary.transform",
    "بيسيندي_فيتور_ليبراري_فاورير_ليبراري_فاورير_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.fourier_library.FourierLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_فاورير_ليبراري_فاورير_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.fourier_library.FourierLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_فاورير_ليبراري_فاورير_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.fourier_library.FourierLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_فاورير_ليبراري_فاورير_ليبراري_فيت": "pysindy.feature_library.fourier_library.FourierLibrary.fit",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_كثير_حدود_ليبراري": "pysindy.feature_library.polynomial_library.PolynomialLibrary",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_كثير_حدود_ليبراري_ترانسفورم": "pysindy.feature_library.polynomial_library.PolynomialLibrary.transform",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_كثير_حدود_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.polynomial_library.PolynomialLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_كثير_حدود_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.polynomial_library.PolynomialLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_كثير_حدود_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.polynomial_library.PolynomialLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_كثير_حدود_ليبراري_فيت": "pysindy.feature_library.polynomial_library.PolynomialLibrary.fit",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_ن_بولي_فيتوريس": "pysindy.feature_library.polynomial_library.n_poly_features",
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_يدينتيتي_ليبراري": "pysindy.feature_library.polynomial_library.IdentityLibrary",
    "بيسيندي_فيتور_ليبراري_كوستوم_ليبراري_كوستوم_ليبراري": "pysindy.feature_library.custom_library.CustomLibrary",
    "بيسيندي_فيتور_ليبراري_كوستوم_ليبراري_كوستوم_ليبراري_ترانسفورم": "pysindy.feature_library.custom_library.CustomLibrary.transform",
    "بيسيندي_فيتور_ليبراري_كوستوم_ليبراري_كوستوم_ليبراري_جلب_فيتور_ناميس": "pysindy.feature_library.custom_library.CustomLibrary.get_feature_names",
    "بيسيندي_فيتور_ليبراري_كوستوم_ليبراري_كوستوم_ليبراري_ضبط_ترانسفورم_ريكويست": "pysindy.feature_library.custom_library.CustomLibrary.set_transform_request",
    "بيسيندي_فيتور_ليبراري_كوستوم_ليبراري_كوستوم_ليبراري_ضبط_فيت_ريكويست": "pysindy.feature_library.custom_library.CustomLibrary.set_fit_request",
    "بيسيندي_فيتور_ليبراري_كوستوم_ليبراري_كوستوم_ليبراري_فيت": "pysindy.feature_library.custom_library.CustomLibrary.fit",
    "بيسيندي_وبتيميزيرس_أساس_أساس_وبتيميزير": "pysindy.optimizers.base.BaseOptimizer",
    "بيسيندي_وبتيميزيرس_أساس_أساس_وبتيميزير_ضبط_بارامس": "pysindy.optimizers.base.BaseOptimizer.set_params",
    "بيسيندي_وبتيميزيرس_أساس_أساس_وبتيميزير_ضبط_سكور_ريكويست": "pysindy.optimizers.base.BaseOptimizer.set_score_request",
    "بيسيندي_وبتيميزيرس_أساس_أساس_وبتيميزير_ضبط_فيت_ريكويست": "pysindy.optimizers.base.BaseOptimizer.set_fit_request",
    "بيسيندي_وبتيميزيرس_أساس_أساس_وبتيميزير_فيت": "pysindy.optimizers.base.BaseOptimizer.fit",
    "بيسيندي_وبتيميزيرس_أساس_ينسيمبل_وبتيميزير": "pysindy.optimizers.base.EnsembleOptimizer",
    "بيسيندي_وبتيميزيرس_أساس_ينسيمبل_وبتيميزير_ضبط_سكور_ريكويست": "pysindy.optimizers.base.EnsembleOptimizer.set_score_request",
    "بيسيندي_وبتيميزيرس_أساس_ينسيمبل_وبتيميزير_ضبط_فيت_ريكويست": "pysindy.optimizers.base.EnsembleOptimizer.set_fit_request",
    "بيسيندي_وبتيميزيرس_ستلسق_STLSQ": "pysindy.optimizers.stlsq.STLSQ",
    "بيسيندي_وبتيميزيرس_ستلسق_STLSQ_ضبط_سكور_ريكويست": "pysindy.optimizers.stlsq.STLSQ.set_score_request",
    "بيسيندي_وبتيميزيرس_ستلسق_STLSQ_ضبط_فيت_ريكويست": "pysindy.optimizers.stlsq.STLSQ.set_fit_request",
    "بيسيندي_وبتيميزيرس_سر_3_SR3": "pysindy.optimizers.sr3.SR3",
    "بيسيندي_وبتيميزيرس_سر_3_SR3_ديسابل_تريمينج": "pysindy.optimizers.sr3.SR3.disable_trimming",
    "بيسيندي_وبتيميزيرس_سر_3_SR3_ضبط_سكور_ريكويست": "pysindy.optimizers.sr3.SR3.set_score_request",
    "بيسيندي_وبتيميزيرس_سر_3_SR3_ضبط_فيت_ريكويست": "pysindy.optimizers.sr3.SR3.set_fit_request",
    "بيسيندي_وبتيميزيرس_سر_3_SR3_كالكولات_ل_0_ويغت": "pysindy.optimizers.sr3.SR3.calculate_l0_weight",
    "بيسيندي_وبتيميزيرس_سر_3_SR3_ينابل_تريمينج": "pysindy.optimizers.sr3.SR3.enable_trimming",
    "بيسيندي_وبتيميزيرس_سر_SSR": "pysindy.optimizers.ssr.SSR",
    "بيسيندي_وبتيميزيرس_سر_SSR_ضبط_سكور_ريكويست": "pysindy.optimizers.ssr.SSR.set_score_request",
    "بيسيندي_وبتيميزيرس_سر_SSR_ضبط_فيت_ريكويست": "pysindy.optimizers.ssr.SSR.set_fit_request",
    "بيسيندي_وبتيميزيرس_فرولس_FROLS": "pysindy.optimizers.frols.FROLS",
    "بيسيندي_وبتيميزيرس_فرولس_FROLS_ضبط_سكور_ريكويست": "pysindy.optimizers.frols.FROLS.set_score_request",
    "بيسيندي_وبتيميزيرس_فرولس_FROLS_ضبط_فيت_ريكويست": "pysindy.optimizers.frols.FROLS.set_fit_request",
    "بيسيندي_وبتيميزيرس_ورابيد_وبتيميزير_ورابيد_وبتيميزير": "pysindy.optimizers.wrapped_optimizer.WrappedOptimizer",
    "بيسيندي_وبتيميزيرس_ورابيد_وبتيميزير_ورابيد_وبتيميزير_بريديكت": "pysindy.optimizers.wrapped_optimizer.WrappedOptimizer.predict",
    "بيسيندي_وبتيميزيرس_ورابيد_وبتيميزير_ورابيد_وبتيميزير_ضبط_بريديكت_ريكويست": "pysindy.optimizers.wrapped_optimizer.WrappedOptimizer.set_predict_request",
    "بيسيندي_وبتيميزيرس_ورابيد_وبتيميزير_ورابيد_وبتيميزير_ضبط_سكور_ريكويست": "pysindy.optimizers.wrapped_optimizer.WrappedOptimizer.set_score_request",
    "بيسيندي_وبتيميزيرس_ورابيد_وبتيميزير_ورابيد_وبتيميزير_ضبط_فيت_ريكويست": "pysindy.optimizers.wrapped_optimizer.WrappedOptimizer.set_fit_request",
    "بيسيندي_وتيلس_أساس_أسقط_نان_سامبليس": "pysindy.utils.base.drop_nan_samples",
    "بيسيندي_وتيلس_أساس_جلب_بروكس": "pysindy.utils.base.get_prox",
    "بيسيندي_وتيلس_أساس_جلب_ريجولاريزاتيون": "pysindy.utils.base.get_regularization",
    "بيسيندي_وتيلس_أساس_ريوردير_كونسترينتس": "pysindy.utils.base.reorder_constraints",
    "بيسيندي_وتيلس_أساس_سطّح_2_د_تال": "pysindy.utils.base.flatten_2d_tall",
    "بيسيندي_وتيلس_أساس_سوبورتس_مولتيبل_تارجيتس": "pysindy.utils.base.supports_multiple_targets",
    "بيسيندي_وتيلس_أساس_فاليدات_كونترول_فاريابليس": "pysindy.utils.base.validate_control_variables",
    "بيسيندي_وتيلس_أساس_فاليدات_نو_ريشاب": "pysindy.utils.base.validate_no_reshape",
    "بيسيندي_وتيلس_أساس_فاليدات_ينبوت": "pysindy.utils.base.validate_input",
    "بيسيندي_وتيلس_أساس_كابيد_سيمبليكس_بروجيكتيون": "pysindy.utils.base.capped_simplex_projection",
    "بيسيندي_وتيلس_وديس_باكتيريال": "pysindy.utils.odes.bacterial",
    "بيسيندي_وتيلس_وديس_بورجيرس_جاليركين": "pysindy.utils.odes.burgers_galerkin",
    "بيسيندي_وتيلس_وديس_بيندولوم_عند_كارت": "pysindy.utils.odes.pendulum_on_cart",
    "بيسيندي_وتيلس_وديس_داوبل_بيندولوم": "pysindy.utils.odes.double_pendulum",
    "بيسيندي_وتيلس_وديس_دوفينج": "pysindy.utils.odes.duffing",
    "بيسيندي_وتيلس_وديس_روسلير": "pysindy.utils.odes.rossler",
    "بيسيندي_وتيلس_وديس_ف_اك": "pysindy.utils.odes.f_acc",
    "بيسيندي_وتيلس_وديس_ف_ستير": "pysindy.utils.odes.f_steer",
    "بيسيندي_وتيلس_وديس_فان_دير_بول": "pysindy.utils.odes.van_der_pol",
    "بيسيندي_وتيلس_وديس_كوبيك_دامبيد_SHO": "pysindy.utils.odes.cubic_damped_SHO",
    "بيسيندي_وتيلس_وديس_كوبيك_وسيلاتور": "pysindy.utils.odes.cubic_oscillator",
    "بيسيندي_وتيلس_وديس_كينيماتيك_كومونرود": "pysindy.utils.odes.kinematic_commonroad",
    "بيسيندي_وتيلس_وديس_لوتكا": "pysindy.utils.odes.lotka",
    "بيسيندي_وتيلس_وديس_لوجيستيك_طبّق": "pysindy.utils.odes.logistic_map",
    "بيسيندي_وتيلس_وديس_لوجيستيك_طبّق_كونترول": "pysindy.utils.odes.logistic_map_control",
    "بيسيندي_وتيلس_وديس_لوجيستيك_طبّق_مولتيكونترول": "pysindy.utils.odes.logistic_map_multicontrol",
    "بيسيندي_وتيلس_وديس_لورينز": "pysindy.utils.odes.lorenz",
    "بيسيندي_وتيلس_وديس_لورينز_كونترول": "pysindy.utils.odes.lorenz_control",
    "بيسيندي_وتيلس_وديس_لورينز_و": "pysindy.utils.odes.lorenz_u",
    "بيسيندي_وتيلس_وديس_لينير_3D": "pysindy.utils.odes.linear_3D",
    "بيسيندي_وتيلس_وديس_لينير_دامبيد_SHO": "pysindy.utils.odes.linear_damped_SHO",
    "بيسيندي_وتيلس_وديس_مهد": "pysindy.utils.odes.mhd",
    "بيسيندي_وتيلس_وديس_مينفيلد": "pysindy.utils.odes.meanfield",
    "بيسيندي_وتيلس_وديس_هوبف": "pysindy.utils.odes.hopf",
    "بيسيندي_وتيلس_وديس_وسيلاتور": "pysindy.utils.odes.oscillator",
    "بيسيندي_وتيلس_وديس_يست": "pysindy.utils.odes.yeast",
    "بيسيندي_وتيلس_وديس_ينزيم": "pysindy.utils.odes.enzyme",
}

PYSINDY_CONSTS = {
    "بيسيندي_فيتور_ليبراري_كثير_حدود_ليبراري_AX_COORD": "pysindy.feature_library.polynomial_library.AX_COORD",
    "بيسيندي_فيرسيون_TYPE_تشيكينج": "pysindy.version.TYPE_CHECKING",
    "بيسيندي_وبتيميزيرس_ورابيد_وبتيميزير_COEF_ثريشولد": "pysindy.optimizers.wrapped_optimizer.COEF_THRESHOLD",
}

IMPORT_MODULES = ['pysindy', 'pysindy.deeptime', 'pysindy.differentiation.base', 'pysindy.differentiation.finite_difference', 'pysindy.differentiation.sindy_derivative', 'pysindy.differentiation.smoothed_finite_difference', 'pysindy.differentiation.spectral_derivative', 'pysindy.feature_library.base', 'pysindy.feature_library.custom_library', 'pysindy.feature_library.fourier_library', 'pysindy.feature_library.generalized_library', 'pysindy.feature_library.parameterized_library', 'pysindy.feature_library.pde_library', 'pysindy.feature_library.polynomial_library', 'pysindy.feature_library.sindy_pi_library', 'pysindy.feature_library.weak_pde_library', 'pysindy.optimizers.base', 'pysindy.optimizers.frols', 'pysindy.optimizers.sr3', 'pysindy.optimizers.ssr', 'pysindy.optimizers.stlsq', 'pysindy.optimizers.wrapped_optimizer', 'pysindy.utils.base', 'pysindy.utils.odes', 'pysindy.version']
IMPORT_CHECK = r"(?<![\w.])(?:pysindy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSINDY_HELP = [
    "# pysindy - مكتبة pysindy للغة APL",
]

_PYSINDY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysindy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSINDY_CONSTS:
        return PYSINDY_CONSTS[word]
    if word in PYSINDY_FUNCS:
        return PYSINDY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSINDY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSINDY_TOKEN.sub(_pysindy_replace, text)
