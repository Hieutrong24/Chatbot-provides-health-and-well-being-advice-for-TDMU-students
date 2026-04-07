import 'env.dart';
import 'flavor.dart';

class AppConfig {
  final String appName;
  final String apiBaseUrl;
  final Flavor flavor;

  const AppConfig({required this.appName, required this.apiBaseUrl, required this.flavor});

  factory AppConfig.fromEnv() {
    return AppConfig(
      appName: Env.appName,
      apiBaseUrl: Env.apiBaseUrl,
      flavor: Env.appEnv == 'production' ? Flavor.production : Flavor.development,
    );
  }
}
