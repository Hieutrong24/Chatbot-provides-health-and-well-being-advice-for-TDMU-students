import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';
import '../../../../core/widgets/app_text_field.dart';
import '../../../../core/widgets/section_card.dart';
import '../controllers/mood_controller.dart';
import '../widgets/mood_selector.dart';

class MoodCheckinPage extends ConsumerStatefulWidget {
  const MoodCheckinPage({super.key});

  @override
  ConsumerState<MoodCheckinPage> createState() => _MoodCheckinPageState();
}

class _MoodCheckinPageState extends ConsumerState<MoodCheckinPage> {
  String selected = 'Ổn';
  final noteController = TextEditingController();

  @override
  void dispose() {
    noteController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final bottomInset = MediaQuery.of(context).viewInsets.bottom;

    return GestureDetector(
      onTap: () => FocusScope.of(context).unfocus(),
      child: Scaffold(
        backgroundColor: const Color(0xFFF4FBFF),
        appBar: AppBar(
          elevation: 0,
          backgroundColor: const Color(0xFFF4FBFF),
          surfaceTintColor: Colors.transparent,
          title: Text(
            'Mood check-in',
            style: theme.textTheme.titleLarge?.copyWith(
              fontWeight: FontWeight.w800,
              color: const Color(0xFF16324F),
            ),
          ),
          actions: [
            Padding(
              padding: const EdgeInsets.only(right: 12),
              child: TextButton(
                onPressed: () => context.push(RouteNames.moodHistory),
                style: TextButton.styleFrom(
                  backgroundColor: Colors.white,
                  foregroundColor: const Color(0xFF2A6F97),
                  padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(14),
                  ),
                ),
                child: const Text('Lịch sử'),
              ),
            ),
          ],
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
          child: SafeArea(
            top: false,
            child: SingleChildScrollView(
              keyboardDismissBehavior: ScrollViewKeyboardDismissBehavior.onDrag,
              padding: EdgeInsets.fromLTRB(
                16,
                8,
                16,
                24 + bottomInset,
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  SectionCard(
                    child: Container(
                      width: double.infinity,
                      padding: const EdgeInsets.all(18),
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(24),
                        gradient: const LinearGradient(
                          begin: Alignment.topLeft,
                          end: Alignment.bottomRight,
                          colors: [
                            Color(0xFFE8F7FF),
                            Color(0xFFF5FCFF),
                          ],
                        ),
                      ),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Container(
                            width: 54,
                            height: 54,
                            decoration: BoxDecoration(
                              borderRadius: BorderRadius.circular(18),
                              gradient: const LinearGradient(
                                colors: [
                                  Color(0xFF7CC6FE),
                                  Color(0xFFBDE0FE),
                                ],
                              ),
                              boxShadow: const [
                                BoxShadow(
                                  color: Color(0x267CC6FE),
                                  blurRadius: 16,
                                  offset: Offset(0, 6),
                                ),
                              ],
                            ),
                            child: const Icon(
                              Icons.self_improvement_rounded,
                              color: Color(0xFF185E8C),
                              size: 28,
                            ),
                          ),
                          const SizedBox(width: 14),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  'Dành vài giây cho bản thân',
                                  style: theme.textTheme.titleMedium?.copyWith(
                                    fontWeight: FontWeight.w800,
                                    color: const Color(0xFF16324F),
                                  ),
                                ),
                                const SizedBox(height: 6),
                                Text(
                                  'Ghi nhận trạng thái hiện tại giúp bạn theo dõi cảm xúc và chăm sóc bản thân tốt hơn theo thời gian.',
                                  style: theme.textTheme.bodyMedium?.copyWith(
                                    color: const Color(0xFF67788F),
                                    height: 1.4,
                                    fontWeight: FontWeight.w500,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                  const SizedBox(height: 18),
                  Text(
                    'Hôm nay bạn cảm thấy thế nào?',
                    style: theme.textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.w800,
                      color: const Color(0xFF16324F),
                    ),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'Chọn trạng thái gần nhất với cảm xúc hiện tại của bạn.',
                    style: theme.textTheme.bodyMedium?.copyWith(
                      color: const Color(0xFF72839A),
                      fontWeight: FontWeight.w500,
                    ),
                  ),
                  const SizedBox(height: 14),
                  MoodSelector(
                    selected: selected,
                    onSelected: (value) => setState(() => selected = value),
                  ),
                  const SizedBox(height: 22),
                  Text(
                    'Ghi chú thêm',
                    style: theme.textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.w800,
                      color: const Color(0xFF16324F),
                    ),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'Bạn có thể viết ngắn gọn điều đang diễn ra với mình.',
                    style: theme.textTheme.bodyMedium?.copyWith(
                      color: const Color(0xFF72839A),
                      fontWeight: FontWeight.w500,
                    ),
                  ),
                  const SizedBox(height: 12),
                  AppTextField(
                    controller: noteController,
                    hint: 'Ghi chú thêm (không bắt buộc)',
                    maxLines: 4,
                  ),
                  const SizedBox(height: 28),
                  Container(
                    width: double.infinity,
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(20),
                      boxShadow: const [
                        BoxShadow(
                          color: Color(0x1A2A6F97),
                          blurRadius: 20,
                          offset: Offset(0, 10),
                        ),
                      ],
                    ),
                    child: AppButton(
                      label: 'Lưu check-in',
                      onPressed: () async {
                        await ref.read(moodControllerProvider.notifier).save(
                          selected,
                          note: noteController.text.trim(),
                        );
                        if (!mounted) return;
                        context.push(RouteNames.moodHistory);
                      },
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}