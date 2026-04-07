import 'package:flutter/material.dart';

class LanguageTile extends StatelessWidget {
  const LanguageTile({super.key, required this.value, required this.onChanged});

  final String value;
  final ValueChanged<String?> onChanged;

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
              Color(0xFF98E2D6),
              Color(0xFFD9F7F0),
            ],
          ),
        ),
        child: const Icon(
          Icons.translate_rounded,
          color: Color(0xFF1E6E63),
        ),
      ),
      title: Text(
        'Ngôn ngữ',
        style: theme.textTheme.titleMedium?.copyWith(
          fontWeight: FontWeight.w800,
          color: const Color(0xFF16324F),
        ),
      ),
      subtitle: Text(
        'Chọn ngôn ngữ hiển thị của ứng dụng.',
        style: theme.textTheme.bodyMedium?.copyWith(
          color: const Color(0xFF6D7E95),
          height: 1.35,
          fontWeight: FontWeight.w500,
        ),
      ),
      trailing: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12),
        decoration: BoxDecoration(
          color: const Color(0xFFF3FAFF),
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: const Color(0xFFDDECF7)),
        ),
        child: DropdownButtonHideUnderline(
          child: DropdownButton<String>(
            value: value,
            borderRadius: BorderRadius.circular(16),
            icon: const Icon(
              Icons.keyboard_arrow_down_rounded,
              color: Color(0xFF2A6F97),
            ),
            style: theme.textTheme.bodyMedium?.copyWith(
              color: const Color(0xFF16324F),
              fontWeight: FontWeight.w700,
            ),
            items: const [
              DropdownMenuItem(value: 'vi', child: Text('Tiếng Việt')),
              DropdownMenuItem(value: 'en', child: Text('Tiếng Anh')),
            ],
            onChanged: onChanged,
          ),
        ),
      ),
    );
  }
}