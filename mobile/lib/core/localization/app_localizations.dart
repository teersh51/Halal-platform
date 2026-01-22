import 'package:flutter/material.dart';

class AppLocalizations {
  final Locale locale;

  AppLocalizations(this.locale);

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations) ?? 
           AppLocalizations(const Locale('en'));
  }

  static const _localizedValues = <String, Map<String, String>>{
    'en': {
      'appTitle': 'Halal Investment',
      'dashboard': 'Dashboard',
      'portfolio': 'Portfolio',
      'projects': 'Projects',
      'invest': 'Invest',
      'profile': 'Profile',
      'transactions': 'Transactions',
      'logout': 'Logout',
      'welcome': 'Welcome back,',
      'quick_actions': 'Quick Actions',
      'browse_projects': 'Browse Projects',
      'my_portfolio': 'My Portfolio',
      'transaction_history': 'Transaction History',
      'risk_warning': 'Risk Warning',
      'invest_now': 'Invest Now',
    },
    'ar': {
      'appTitle': 'الاستثمار الحلال',
      'dashboard': 'لوحة القيادة',
      'portfolio': 'محفظتي',
      'projects': 'المشاريع',
      'invest': 'استثمر',
      'profile': 'الملف الشخصي',
      'transactions': 'المعاملات',
      'logout': 'تسجيل خروج',
      'welcome': 'مرحباً بك،',
      'quick_actions': 'إجراءات سريعة',
      'browse_projects': 'تصفح المشاريع',
      'my_portfolio': 'محفظتي الاستثمارية',
      'transaction_history': 'سجل المعاملات',
      'risk_warning': 'تحذير المخاطر',
      'invest_now': 'استثمر الآن',
    },
  };

  String get(String key) {
    return _localizedValues[locale.languageCode]?[key] ?? key;
  }
  
  bool get isRtl => locale.languageCode == 'ar';
}

class AppLocalizationsDelegate extends LocalizationsDelegate<AppLocalizations> {
  const AppLocalizationsDelegate();

  @override
  bool isSupported(Locale locale) => ['en', 'ar'].contains(locale.languageCode);

  @override
  Future<AppLocalizations> load(Locale locale) async {
    return AppLocalizations(locale);
  }

  @override
  bool shouldReload(AppLocalizationsDelegate old) => false;
}
