import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/widgets/app_empty_view.dart';
import '../controllers/mood_controller.dart';
import '../widgets/mood_chart_card.dart';

class MoodHistoryPage extends ConsumerWidget {
  const MoodHistoryPage({super.key});

  IconData _moodIcon(String mood) {
    switch (mood) {
      case 'Rất tốt':
        return Icons.sentiment_very_satisfied_rounded;
      case 'Ổn':
        return Icons.sentiment_satisfied_alt_rounded;
      case 'Căng thẳng':
        return Icons.psychology_alt_rounded;
      case 'Mệt mỏi':
        return Icons.hotel_rounded;
      case 'Buồn':
        return Icons.cloud_rounded;
      default:
        return Icons.mood_rounded;
    }
  }

  List<Color> _moodColors(String mood) {
    switch (mood) {
      case 'Rất tốt':
        return const [Color(0xFF98E2D6), Color(0xFFCFF7EF)];
      case 'Ổn':
        return const [Color(0xFF8EC5FC), Color(0xFFD9F0FF)];
      case 'Căng thẳng':
        return const [Color(0xFFFFC58F), Color(0xFFFFE6C7)];
      case 'Mệt mỏi':
        return const [Color(0xFFC6B4F7), Color(0xFFE9DEFF)];
      case 'Buồn':
        return const [Color(0xFFFFB3C7), Color(0xFFFFE1EA)];
      default:
        return const [Color(0xFFBDE0FE), Color(0xFFEAF7FF)];
    }
  }

  String _formatDate(DateTime dateTime) {
    final day = dateTime.day.toString().padLeft(2, '0');
    final month = dateTime.month.toString().padLeft(2, '0');
    final year = dateTime.year.toString();
    final hour = dateTime.hour.toString().padLeft(2, '0');
    final minute = dateTime.minute.toString().padLeft(2, '0');
    return '$day/$month/$year • $hour:$minute';
  }

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final state = ref.watch(moodControllerProvider);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFF),
      appBar: AppBar(
        elevation: 0,
        backgroundColor: const Color(0xFFF4FBFF),
        surfaceTintColor: Colors.transparent,
        title: Text(
          'Lịch sử cảm xúc',
          style: theme.textTheme.titleLarge?.copyWith(
            fontWeight: FontWeight.w800,
            color: const Color(0xFF16324F),
          ),
        ),
      ),
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [
              Color(0xFFF4FBFF),
              Color(0xFFEAF7FF),
              Color(0xFFF8FDFF),
            ],
          ),
        ),
        child: state.when(
          data: (items) {
            if (items.isEmpty) {
              return const AppEmptyView(
                title: 'Chưa có dữ liệu',
                subtitle: 'Hãy thực hiện check-in đầu tiên để xem lịch sử cảm xúc.',
              );
            }

            return ListView(
              padding: const EdgeInsets.fromLTRB(16, 8, 16, 24),
              children: [
                Container(
                  padding: const EdgeInsets.all(18),
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(24),
                    gradient: const LinearGradient(
                      begin: Alignment.topLeft,
                      end: Alignment.bottomRight,
                      colors: [
                        Color(0xFFE8F7FF),
                        Color(0xFFF6FCFF),
                      ],
                    ),
                    boxShadow: const [
                      BoxShadow(
                        color: Color(0x120C4A6E),
                        blurRadius: 20,
                        offset: Offset(0, 10),
                      ),
                    ],
                  ),
                  child: Row(
                    children: [
                      Container(
                        width: 52,
                        height: 52,
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(18),
                          gradient: const LinearGradient(
                            colors: [
                              Color(0xFF7CC6FE),
                              Color(0xFFBDE0FE),
                            ],
                          ),
                        ),
                        child: const Icon(
                          Icons.insights_rounded,
                          color: Color(0xFF185E8C),
                        ),
                      ),
                      const SizedBox(width: 14),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              'Theo dõi cảm xúc của bạn',
                              style: theme.textTheme.titleMedium?.copyWith(
                                fontWeight: FontWeight.w800,
                                color: const Color(0xFF16324F),
                              ),
                            ),
                            const SizedBox(height: 4),
                            Text(
                              'Bạn đã thực hiện ${items.length} lần check-in.',
                              style: theme.textTheme.bodyMedium?.copyWith(
                                color: const Color(0xFF6D7E95),
                                fontWeight: FontWeight.w500,
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 16),
                MoodChartCard(entries: items),
                const SizedBox(height: 16),
                ...items.asMap().entries.map(
                      (entry) {
                    final item = entry.value;
                    final colors = _moodColors(item.mood);

                    return Container(
                      margin: const EdgeInsets.only(bottom: 12),
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(24),
                        gradient: const LinearGradient(
                          begin: Alignment.topLeft,
                          end: Alignment.bottomRight,
                          colors: [
                            Colors.white,
                            Color(0xFFF8FCFF),
                          ],
                        ),
                        border: Border.all(color: const Color(0xFFE2EEF7)),
                        boxShadow: const [
                          BoxShadow(
                            color: Color(0x100C4A6E),
                            blurRadius: 18,
                            offset: Offset(0, 8),
                          ),
                        ],
                      ),
                      child: ListTile(
                        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                        leading: Container(
                          width: 52,
                          height: 52,
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(18),
                            gradient: LinearGradient(colors: colors),
                          ),
                          child: Icon(
                            _moodIcon(item.mood),
                            color: const Color(0xFF214E73),
                          ),
                        ),
                        title: Text(
                          item.mood,
                          style: theme.textTheme.titleMedium?.copyWith(
                            fontWeight: FontWeight.w800,
                            color: const Color(0xFF16324F),
                          ),
                        ),
                        subtitle: Padding(
                          padding: const EdgeInsets.only(top: 6),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                item.note.isEmpty ? 'Không có ghi chú thêm' : item.note,
                                style: theme.textTheme.bodyMedium?.copyWith(
                                  color: const Color(0xFF6D7E95),
                                  height: 1.35,
                                  fontWeight: FontWeight.w500,
                                ),
                              ),
                              const SizedBox(height: 6),
                              Text(
                                _formatDate(item.createdAt),
                                style: theme.textTheme.bodySmall?.copyWith(
                                  color: const Color(0xFF8A98AB),
                                  fontWeight: FontWeight.w600,
                                ),
                              ),
                            ],
                          ),
                        ),
                        trailing: Container(
                          decoration: BoxDecoration(
                            color: const Color(0xFFFFF1F4),
                            borderRadius: BorderRadius.circular(14),
                          ),
                          child: IconButton(
                            icon: const Icon(
                              Icons.delete_outline_rounded,
                              color: Color(0xFFD9536F),
                            ),
                            onPressed: () => ref.read(moodControllerProvider.notifier).delete(entry.key),
                          ),
                        ),
                      ),
                    );
                  },
                ),
              ],
            );
          },
          error: (e, _) => Center(
            child: Text(
              '$e',
              style: theme.textTheme.bodyMedium?.copyWith(
                color: const Color(0xFFB5475C),
                fontWeight: FontWeight.w600,
              ),
            ),
          ),
          loading: () => const Center(child: CircularProgressIndicator()),
        ),
      ),
    );
  }
}