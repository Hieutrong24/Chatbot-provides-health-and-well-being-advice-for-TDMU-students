import 'package:flutter/material.dart';

class PrivacyTile extends StatelessWidget {
  const PrivacyTile({super.key});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return ListTile(
      contentPadding: const EdgeInsets.symmetric(horizontal: 4, vertical: 4),
      leading: Container(
        width: 48,
        height: 48,
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(16),
          gradient: const LinearGradient(
            colors: [
              Color(0xFF8EC5FC),
              Color(0xFFDFF2FF),
            ],
          ),
        ),
        child: const Icon(
          Icons.verified_user_outlined,
          color: Color(0xFF245C8C),
        ),
      ),
      title: Text(
        'Quyền riêng tư',
        style: theme.textTheme.titleMedium?.copyWith(
          fontWeight: FontWeight.w800,
          color: const Color(0xFF16324F),
        ),
      ),
      subtitle: Text(
        'Dữ liệu được giả danh hóa và chỉ dùng để cải thiện hệ thống.',
        style: theme.textTheme.bodyMedium?.copyWith(
          color: const Color(0xFF6D7E95),
          height: 1.35,
          fontWeight: FontWeight.w500,
        ),
      ),
      trailing: Container(
        width: 40,
        height: 40,
        decoration: BoxDecoration(
          color: const Color(0xFFEFF8FF),
          borderRadius: BorderRadius.circular(14),
        ),
        child: const Icon(
          Icons.lock_outline_rounded,
          color: Color(0xFF2A6F97),
        ),
      ),
    );
  }
}