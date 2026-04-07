import 'package:flutter/material.dart';

import '../../../../core/widgets/section_card.dart';
import '../../domain/entities/mood_entry_entity.dart';

class MoodChartCard extends StatelessWidget {
  const MoodChartCard({super.key, required this.entries});

  final List<MoodEntryEntity> entries;

  int _score(String mood) {
    switch (mood) {
      case 'Rất tốt':
        return 5;
      case 'Ổn':
        return 4;
      case 'Căng thẳng':
        return 3;
      case 'Mệt mỏi':
        return 2;
      case 'Buồn':
        return 1;
      default:
        return 0;
    }
  }

  String _statusLabel(double avg) {
    if (avg >= 4.5) return 'Rất tích cực';
    if (avg >= 3.5) return 'Khá ổn định';
    if (avg >= 2.5) return 'Cần cân bằng thêm';
    if (avg >= 1.5) return 'Có dấu hiệu mệt mỏi';
    return 'Cần quan tâm nhiều hơn';
  }

  Color _progressColor(double avg) {
    if (avg >= 4) return const Color(0xFF43BFA3);
    if (avg >= 3) return const Color(0xFF4A90E2);
    if (avg >= 2) return const Color(0xFFF0A35E);
    return const Color(0xFFD96C84);
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final avg = entries.isEmpty
        ? 0.0
        : entries.map((e) => _score(e.mood)).reduce((a, b) => a + b) / entries.length;
    final progressColor = _progressColor(avg);

    return SectionCard(
      child: Container(
        width: double.infinity,
        padding: const EdgeInsets.all(18),
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(24),
          gradient: const LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [
              Color(0xFFEAF8FF),
              Color(0xFFF7FCFF),
            ],
          ),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  width: 48,
                  height: 48,
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(16),
                    gradient: const LinearGradient(
                      colors: [
                        Color(0xFF7CC6FE),
                        Color(0xFFBDE0FE),
                      ],
                    ),
                  ),
                  child: const Icon(
                    Icons.auto_graph_rounded,
                    color: Color(0xFF1A5D87),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'Xu hướng cảm xúc',
                    style: theme.textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.w800,
                      color: const Color(0xFF16324F),
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 14),
            Text(
              _statusLabel(avg),
              style: theme.textTheme.titleSmall?.copyWith(
                fontWeight: FontWeight.w800,
                color: progressColor,
              ),
            ),
            const SizedBox(height: 6),
            Text(
              'Điểm trung bình: ${avg.toStringAsFixed(1)}/5 • ${entries.length} lần check-in',
              style: theme.textTheme.bodyMedium?.copyWith(
                color: const Color(0xFF6D7E95),
                fontWeight: FontWeight.w500,
              ),
            ),
            const SizedBox(height: 14),
            ClipRRect(
              borderRadius: BorderRadius.circular(999),
              child: LinearProgressIndicator(
                value: avg / 5,
                minHeight: 12,
                backgroundColor: const Color(0xFFDDECF7),
                valueColor: AlwaysStoppedAnimation<Color>(progressColor),
              ),
            ),
          ],
        ),
      ),
    );
  }
}