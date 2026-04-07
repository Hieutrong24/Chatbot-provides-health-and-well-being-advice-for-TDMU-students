import 'package:flutter/material.dart';

class ClearDataTile extends StatelessWidget {
  const ClearDataTile({super.key, required this.onTap});

  final VoidCallback onTap;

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
              Color(0xFFFFC2CF),
              Color(0xFFFFE5EC),
            ],
          ),
        ),
        child: const Icon(
          Icons.delete_sweep_rounded,
          color: Color(0xFFD9536F),
        ),
      ),
      title: Text(
        'Xóa dữ liệu cục bộ',
        style: theme.textTheme.titleMedium?.copyWith(
          fontWeight: FontWeight.w800,
          color: const Color(0xFF16324F),
        ),
      ),
      subtitle: Text(
        'Xóa dữ liệu lưu trên thiết bị trong bản demo hiện tại.',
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
          color: const Color(0xFFFFF1F4),
          borderRadius: BorderRadius.circular(14),
        ),
        child: const Icon(
          Icons.chevron_right_rounded,
          color: Color(0xFFD9536F),
        ),
      ),
      onTap: onTap,
    );
  }
}