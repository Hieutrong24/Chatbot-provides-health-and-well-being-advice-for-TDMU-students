import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';
import '../controllers/wellbeing_controller.dart';
import '../widgets/assessment_form.dart';

class WellbeingAssessmentPage extends ConsumerStatefulWidget {
  const WellbeingAssessmentPage({super.key});

  @override
  ConsumerState<WellbeingAssessmentPage> createState() => _WellbeingAssessmentPageState();
}

class _WellbeingAssessmentPageState extends ConsumerState<WellbeingAssessmentPage> {
  late List<int> answers;

  @override
  void initState() {
    super.initState();
    final questions = ref.read(wellbeingControllerProvider).questions;
    answers = List<int>.filled(questions.length, 0);
  }

  @override
  Widget build(BuildContext context) {
    final controller = ref.watch(wellbeingControllerProvider);
    final questions = controller.questions;

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFB),
      appBar: AppBar(
        elevation: 0,
        backgroundColor: Colors.transparent,
        foregroundColor: const Color(0xFF173D39),
        title: const Text(
          'Đánh giá căng thẳng cơ bản',
          style: TextStyle(fontWeight: FontWeight.w700),
        ),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(18),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(28),
                gradient: const LinearGradient(
                  colors: [
                    Color(0xFFE4F8F5),
                    Color(0xFFD2F0EC),
                    Color(0xFFC1E6E3),
                  ],
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                ),
                boxShadow: [
                  BoxShadow(
                    color: const Color(0xFF2A9D8F).withOpacity(0.10),
                    blurRadius: 24,
                    offset: const Offset(0, 10),
                  ),
                ],
              ),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Container(
                    height: 54,
                    width: 54,
                    decoration: BoxDecoration(
                      color: Colors.white.withOpacity(0.72),
                      borderRadius: BorderRadius.circular(18),
                    ),
                    child: const Icon(
                      Icons.psychology_alt_rounded,
                      color: Color(0xFF2A9D8F),
                      size: 28,
                    ),
                  ),
                  const SizedBox(width: 14),
                  const Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'Khảo sát nhanh trạng thái hiện tại',
                          style: TextStyle(
                            fontSize: 17,
                            fontWeight: FontWeight.w800,
                            color: Color(0xFF173D39),
                          ),
                        ),
                        SizedBox(height: 6),
                        Text(
                          'Hãy chọn mức độ phù hợp nhất với cảm nhận của bạn trong thời gian gần đây.',
                          style: TextStyle(
                            fontSize: 13.5,
                            height: 1.5,
                            color: Color(0xFF55716E),
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),
            AssessmentForm(
              questions: questions,
              answers: answers,
              onAnswerChanged: (index, value) => setState(() => answers[index] = value),
            ),
            const SizedBox(height: 18),
            AppButton(
              label: 'Xem kết quả',
              onPressed: () => context.push(
                RouteNames.wellbeingResult,
                extra: controller.calculateScore(answers),
              ),
            ),
          ],
        ),
      ),
    );
  }
}