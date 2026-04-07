import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/theme/app_colors.dart';
import '../controllers/splash_controller.dart';

class SplashPage extends ConsumerStatefulWidget {
  const SplashPage({super.key});

  @override
  ConsumerState<SplashPage> createState() => _SplashPageState();
}

class _SplashPageState extends ConsumerState<SplashPage> {
  @override
  void initState() {
    super.initState();
    Future<void>.microtask(() async {
      await Future<void>.delayed(const Duration(milliseconds: 800));
      if (!mounted) return;
      final route = await ref.read(splashControllerProvider).resolveInitialRoute();
      if (mounted) context.go(route);
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            colors: [AppColors.navy, AppColors.primary],
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
          ),
        ),
        child: const Center(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              CircleAvatar(radius: 42, backgroundColor: Colors.white24, child: Icon(Icons.favorite_rounded, size: 42, color: Colors.white)),
              SizedBox(height: 18),
              Text('TDMU Care', style: TextStyle(color: Colors.white, fontSize: 28, fontWeight: FontWeight.w800)),
              SizedBox(height: 8),
              Text('An toàn • Riêng tư • Đồng hành', style: TextStyle(color: Colors.white70)),
            ],
          ),
        ),
      ),
    );
  }
}
