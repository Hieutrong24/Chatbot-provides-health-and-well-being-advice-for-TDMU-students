import 'package:flutter/material.dart';

import '../../../../core/di/injector.dart';
import '../../../../core/widgets/app_button.dart';
import '../../domain/usecases/forgot_password.dart';

class ForgotPasswordPage extends StatefulWidget {
  const ForgotPasswordPage({super.key});

  @override
  State<ForgotPasswordPage> createState() => _ForgotPasswordPageState();
}

class _ForgotPasswordPageState extends State<ForgotPasswordPage> {
  final _formKey = GlobalKey<FormState>();
  final _emailController = TextEditingController();
  bool _isLoading = false;
  String? _message;
  String? _error;

  @override
  void dispose() {
    _emailController.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    setState(() {
      _isLoading = true;
      _message = null;
      _error = null;
    });

    try {
      await sl<ForgotPassword>()(email: _emailController.text.trim());
      if (!mounted) {
        return;
      }
      setState(() {
        _isLoading = false;
        _message = 'Nếu email tồn tại, hệ thống đã chuẩn bị yêu cầu đặt lại mật khẩu.';
      });
    } catch (error) {
      if (!mounted) {
        return;
      }
      setState(() {
        _isLoading = false;
        _error = _normalizeError(error);
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Quên mật khẩu')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text('Nhập email tài khoản để nhận hướng dẫn đặt lại mật khẩu.'),
              const SizedBox(height: 16),
              TextFormField(
                controller: _emailController,
                keyboardType: TextInputType.emailAddress,
                decoration: const InputDecoration(labelText: 'Email'),
                validator: (value) => (value == null || !value.contains('@')) ? 'Email không hợp lệ' : null,
              ),
              const SizedBox(height: 16),
              if (_message != null) Text(_message!, style: const TextStyle(color: Colors.green)),
              if (_error != null) Text(_error!, style: const TextStyle(color: Colors.red)),
              const SizedBox(height: 16),
              AppButton(label: 'Gửi yêu cầu', isLoading: _isLoading, onPressed: _submit),
            ],
          ),
        ),
      ),
    );
  }

  String _normalizeError(Object error) {
    final raw = error.toString();
    return raw.startsWith('Exception: ') ? raw.substring('Exception: '.length) : raw;
  }
}
