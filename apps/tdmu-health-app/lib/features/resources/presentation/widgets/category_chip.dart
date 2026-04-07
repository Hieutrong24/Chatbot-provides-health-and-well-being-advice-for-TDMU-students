import 'package:flutter/material.dart';

class CategoryChip extends StatelessWidget {
  const CategoryChip({super.key, required this.label});

  final String label;

  IconData _getIcon(String category) {
    final normalized = category.toLowerCase();

    if (normalized.contains('thư giãn')) return Icons.spa_rounded;
    if (normalized.contains('căng thẳng')) return Icons.cloud_outlined;
    if (normalized.contains('giấc ngủ')) return Icons.nightlight_round;
    if (normalized.contains('cảm xúc')) return Icons.favorite_rounded;
    if (normalized.contains('vận động')) return Icons.directions_run_rounded;
    if (normalized.contains('dinh dưỡng')) return Icons.restaurant_rounded;
    if (normalized.contains('khẩn cấp')) return Icons.emergency_rounded;

    return Icons.bookmark_rounded;
  }

  Color _getIconColor(String category) {
    final normalized = category.toLowerCase();

    if (normalized.contains('thư giãn')) return const Color(0xFF4DB6AC);
    if (normalized.contains('căng thẳng')) return const Color(0xFF64B5F6);
    if (normalized.contains('giấc ngủ')) return const Color(0xFF7986CB);
    if (normalized.contains('cảm xúc')) return const Color(0xFFFF8AAE);
    if (normalized.contains('vận động')) return const Color(0xFF81C784);
    if (normalized.contains('dinh dưỡng')) return const Color(0xFFFFB74D);
    if (normalized.contains('khẩn cấp')) return const Color(0xFFE57373);

    return const Color(0xFF2A9D8F);
  }

  @override
  Widget build(BuildContext context) {
    final iconColor = _getIconColor(label);

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: const Color(0xFFD8ECE8)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(
            height: 26,
            width: 26,
            decoration: BoxDecoration(
              color: iconColor.withOpacity(0.14),
              shape: BoxShape.circle,
            ),
            child: Icon(
              _getIcon(label),
              size: 15,
              color: iconColor,
            ),
          ),
          const SizedBox(width: 8),
          Text(
            label,
            style: const TextStyle(
              fontSize: 12.5,
              fontWeight: FontWeight.w700,
              color: Color(0xFF3B5D59),
            ),
          ),
        ],
      ),
    );
  }
}