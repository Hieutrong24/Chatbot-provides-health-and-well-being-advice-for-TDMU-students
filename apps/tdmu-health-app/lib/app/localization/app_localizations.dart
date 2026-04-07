import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';

class AppLocalizations {
  AppLocalizations(this.locale);

  final Locale locale;

  static const supportedLocales = [Locale('vi'), Locale('en')];

  static const localizationsDelegates = <LocalizationsDelegate<dynamic>>[
    _AppLocalizationsDelegate(),
    GlobalMaterialLocalizations.delegate,
    GlobalWidgetsLocalizations.delegate,
    GlobalCupertinoLocalizations.delegate,
  ];

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations) ??
        AppLocalizations(const Locale('vi'));
  }

  static const _values = {
    'vi': {
      'appName': 'TDMU Care',
      'welcomeTitle': 'Chăm sóc sức khỏe tinh thần mỗi ngày',
      'welcomeBody': 'Trò chuyện an toàn, ghi nhận cảm xúc và tiếp cận tài nguyên hỗ trợ dành cho sinh viên TDMU.',
      'continue': 'Tiếp tục',
    },
    'en': {
      'appName': 'TDMU Care',
      'welcomeTitle': 'Daily wellbeing support',
      'welcomeBody': 'A safe companion for conversations, mood tracking, and student wellbeing resources.',
      'continue': 'Continue',
    },
  };

  String text(String key) {
    return _values[locale.languageCode]?[key] ?? _values['en']![key] ?? key;
  }
}

class _AppLocalizationsDelegate extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  bool isSupported(Locale locale) =>
      AppLocalizations.supportedLocales.any((e) => e.languageCode == locale.languageCode);

  @override
  Future<AppLocalizations> load(Locale locale) =>
      SynchronousFuture<AppLocalizations>(AppLocalizations(locale));

  @override
  bool shouldReload(covariant LocalizationsDelegate<AppLocalizations> old) => false;
}
