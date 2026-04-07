import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../controllers/auth_session_controller.dart';
import '../widgets/auth_form.dart';

class RegisterPage extends ConsumerWidget {
  const RegisterPage({super.key});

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
        title: const Text('Tạo tài khoản'),
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Column(
            children: [
              const SizedBox(height: 12),
              AuthForm(
                title: 'Tạo tài khoản mới',
                subtitle:
                'Bạn vẫn có thể dùng ứng dụng ở chế độ ẩn danh. Tạo tài khoản khi muốn đồng bộ và quản lý lâu dài.',
                submitLabel: 'Tạo tài khoản',
                includeFullName: true,
                isLoading: state.isLoading,
                errorMessage: state.errorMessage,
                onSubmit: ({
                  required fullName,
                  required email,
                  required password,
                }) async {
                  final ok = await controller.register(
                    fullName: fullName,
                    email: email,
                    password: password,
                  );
                  if (ok && context.mounted) {
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(
                        content: Text(
                          'Tạo tài khoản thành công. Hãy đăng nhập để tiếp tục. Nếu hệ thống bật xác nhận email, vui lòng kiểm tra hộp thư của bạn.',
                        ),
                      ),
                    );
                    context.go(RouteNames.login);
                  }
                },
                footer: Center(
                  child: TextButton(
                    onPressed: () => context.push(RouteNames.login),
                    child: const Text('Đã có tài khoản? Đăng nhập'),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
