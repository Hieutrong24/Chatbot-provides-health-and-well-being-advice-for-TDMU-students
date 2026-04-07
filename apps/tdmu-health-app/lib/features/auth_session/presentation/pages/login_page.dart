import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../controllers/auth_session_controller.dart';
import '../widgets/auth_form.dart';

class LoginPage extends ConsumerWidget {
  const LoginPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(authSessionControllerProvider);
    final controller = ref.read(authSessionControllerProvider.notifier);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFF),
      appBar: AppBar(
        backgroundColor: const Color(0xFFF4FBFF),
        elevation: 0,
        surfaceTintColor: Colors.transparent,
        title: const Text('Đăng nhập'),
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Column(
            children: [
              const SizedBox(height: 12),
              AuthForm(
                title: 'Chào mừng bạn quay lại',
                subtitle:
                'Đăng nhập để đồng bộ phiên sử dụng và quản lý tài khoản thuận tiện hơn.',
                submitLabel: 'Đăng nhập',
                isLoading: state.isLoading,
                errorMessage: state.errorMessage,
                onSubmit: ({
                  required fullName,
                  required email,
                  required password,
                }) async {
                  final ok = await controller.login(
                    email: email,
                    password: password,
                  );
                  if (ok) {
                    ref.invalidate(currentSessionProvider);
                  }
                  if (ok && context.mounted) {
                    context.go(RouteNames.home);
                  }
                },
                footer: Column(
                  children: [
                    Center(
                      child: TextButton(
                        onPressed: () => context.push(RouteNames.forgotPassword),
                        child: const Text('Quên mật khẩu?'),
                      ),
                    ),
                    Center(
                      child: TextButton(
                        onPressed: () => context.push(RouteNames.register),
                        child: const Text('Chưa có tài khoản? Tạo tài khoản'),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
