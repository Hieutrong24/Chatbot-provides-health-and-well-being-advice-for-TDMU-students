import 'package:flutter/material.dart';

import '../../../../core/widgets/section_card.dart';

class ScoreCard extends StatelessWidget {
  const ScoreCard({
    super.key,
    required this.score,
    required this.level,
    required this.message,
  });

  final int score;
  final String level;
  final String message;

  Color _getLevelColor() {
    switch (level) {
      case 'Thấp':
        return const Color(0xFF2A9D8F);
      case 'Trung bình':
        return const Color(0xFFF0A85A);
      case 'Cao':
        return const Color(0xFFE67E73);
      default:
        return const Color(0xFF2A9D8F);
    }
  }

  IconData _getLevelIcon() {
    switch (level) {
      case 'Thấp':
        return Icons.sentiment_satisfied_alt_rounded;
      case 'Trung bình':
        return Icons.sentiment_neutral_rounded;
      case 'Cao':
        return Icons.warning_amber_rounded;
      default:
        return Icons.favorite_rounded;
    }
  }

  @override
  Widget build(BuildContext context) {
    final accent = _getLevelColor();

    return SectionCard(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                height: 52,
                width: 52,
                decoration: BoxDecoration(
                  color: accent.withOpacity(0.12),
                  borderRadius: BorderRadius.circular(18),
                ),
                child: Icon(
                  _getLevelIcon(),
                  color: accent,
                  size: 28,
                ),
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Text(
                  'Kết quả đánh giá',
                  style: Theme.of(context).textTheme.titleLarge?.copyWith(
                    fontWeight: FontWeight.w800,
                    color: const Color(0xFF173D39),
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 18),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
            decoration: BoxDecoration(
              color: const Color(0xFFF8FCFC),
              borderRadius: BorderRadius.circular(18),
              border: Border.all(color: const Color(0xFFDFECEA)),
            ),
            child: Row(
              children: [
                Expanded(
                  child: _InfoBlock(
                    label: 'Điểm số',
                    value: '$score',
                    valueColor: const Color(0xFF173D39),
                  ),
                ),
                Container(
                  width: 1,
                  height: 48,
                  color: const Color(0xFFE2ECEB),
                ),
                Expanded(
                  child: _InfoBlock(
                    label: 'Mức độ',
                    value: level,
                    valueColor: accent,
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 16),
          Text(
            'Nhận định',
            style: Theme.of(context).textTheme.titleMedium?.copyWith(
              fontWeight: FontWeight.w800,
              color: const Color(0xFF1C433F),
            ),
          ),
          const SizedBox(height: 8),
          Text(
            message,
            style: Theme.of(context).textTheme.bodyMedium?.copyWith(
              height: 1.65,
              color: const Color(0xFF5D7774),
            ),
          ),
        ],
      ),
    );
  }
}

class _InfoBlock extends StatelessWidget {
  const _InfoBlock({
    required this.label,
    required this.value,
    required this.valueColor,
  });

  final String label;
  final String value;
  final Color valueColor;

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Text(
          label,
          style: const TextStyle(
            fontSize: 12.5,
            fontWeight: FontWeight.w600,
            color: Color(0xFF6B8380),
          ),
        ),
        const SizedBox(height: 6),
        Text(
          value,
          style: TextStyle(
            fontSize: 22,
            fontWeight: FontWeight.w800,
            color: valueColor,
          ),
        ),
      ],
    );
  }
}