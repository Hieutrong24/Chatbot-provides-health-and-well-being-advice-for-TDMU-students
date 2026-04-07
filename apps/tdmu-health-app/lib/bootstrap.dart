import 'package:flutter/widgets.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'app/app.dart';
import 'core/di/injector.dart';

Future<void> bootstrap() async {
  WidgetsFlutterBinding.ensureInitialized();
  await _loadEnvironment();
  await configureDependencies();
  runApp(const ProviderScope(child: TDMUHealthApp()));
}

Future<void> _loadEnvironment() async {
  try {
    await dotenv.load(fileName: '.env');
    return;
  } catch (_) {}

  try {
    await dotenv.load(fileName: '.env.example');
  } catch (_) {}
}