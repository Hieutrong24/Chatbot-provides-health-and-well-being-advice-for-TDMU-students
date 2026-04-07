import 'package:flutter/foundation.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';

class Env {
  static String get apiBaseUrl {
    final raw = dotenv.env['API_BASE_URL'];
    final value = raw != null && raw.trim().isNotEmpty ? raw.trim() : _defaultBaseUrl();
    return _normalizeBaseUrl(value);
  }

  static String get appName {
    final value = dotenv.env['APP_NAME']?.trim();
    return value == null || value.isEmpty ? 'TDMU Health App' : value;
  }

  static String get appEnv {
    final value = dotenv.env['APP_ENV']?.trim();
    return value == null || value.isEmpty ? 'development' : value;
  }

  static bool get isProduction => appEnv.toLowerCase() == 'production';

  static String _defaultBaseUrl() {
    if (kIsWeb) {
      return 'http://127.0.0.1:8000/api/v1';
    }

    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return 'http://10.0.2.2:8000/api/v1';
      default:
        return 'http://127.0.0.1:8000/api/v1';
    }
  }

  static String _normalizeBaseUrl(String value) {
    var normalized = value.trim();
    while (normalized.endsWith('/')) {
      normalized = normalized.substring(0, normalized.length - 1);
    }

    if (normalized.endsWith('/api/v1')) {
      return normalized;
    }

    if (normalized.endsWith('/api')) {
      return '$normalized/v1';
    }

    final uri = Uri.tryParse(normalized);
    if (uri != null && (uri.path.isEmpty || uri.path == '/')) {
      return '$normalized/api/v1';
    }

    return normalized;
  }
}