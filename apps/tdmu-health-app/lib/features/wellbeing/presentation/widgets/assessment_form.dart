import 'package:flutter/material.dart';

import '../../domain/entities/wellbeing_question_entity.dart';

class AssessmentForm extends StatelessWidget {
  const AssessmentForm({
    super.key,
    required this.questions,
    required this.answers,
    required this.onAnswerChanged,
  });

  final List<WellbeingQuestionEntity> questions;
  final List<int> answers;
  final void Function(int index, int value) onAnswerChanged;

  @override
  Widget build(BuildContext context) {
    return Column(
      children: List.generate(questions.length, (index) {
        return Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Container(
            width: double.infinity,
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(24),
              border: Border.all(color: const Color(0xFFD9ECE9)),
              boxShadow: [
                BoxShadow(
                  color: Colors.black.withOpacity(0.03),
                  blurRadius: 14,
                  offset: const Offset(0, 6),
                ),
              ],
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Container(
                      height: 34,
                      width: 34,
                      decoration: BoxDecoration(
                        color: const Color(0xFFE9F8F4),
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: const Icon(
                        Icons.checklist_rounded,
                        color: Color(0xFF2A9D8F),
                        size: 20,
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        'Câu ${index + 1}',
                        style: const TextStyle(
                          fontSize: 13,
                          fontWeight: FontWeight.w700,
                          color: Color(0xFF218A7A),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                Text(
                  questions[index].question,
                  style: Theme.of(context).textTheme.titleMedium?.copyWith(
                    fontWeight: FontWeight.w800,
                    height: 1.4,
                    color: const Color(0xFF1B413D),
                  ),
                ),
                const SizedBox(height: 14),
                Theme(
                  data: Theme.of(context).copyWith(
                    segmentedButtonTheme: SegmentedButtonThemeData(
                      style: ButtonStyle(
                        backgroundColor: WidgetStateProperty.resolveWith((states) {
                          if (states.contains(WidgetState.selected)) {
                            return const Color(0xFFE7F8F4);
                          }
                          return const Color(0xFFF8FCFC);
                        }),
                        foregroundColor: WidgetStateProperty.resolveWith((states) {
                          if (states.contains(WidgetState.selected)) {
                            return const Color(0xFF1E8475);
                          }
                          return const Color(0xFF617A77);
                        }),
                        side: WidgetStateProperty.resolveWith((states) {
                          if (states.contains(WidgetState.selected)) {
                            return const BorderSide(color: Color(0xFFB8E4D9));
                          }
                          return const BorderSide(color: Color(0xFFDCEBEB));
                        }),
                        shape: WidgetStatePropertyAll(
                          RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(14),
                          ),
                        ),
                        textStyle: const WidgetStatePropertyAll(
                          TextStyle(
                            fontSize: 12.5,
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                        padding: const WidgetStatePropertyAll(
                          EdgeInsets.symmetric(horizontal: 10, vertical: 12),
                        ),
                      ),
                    ),
                  ),
                  child: SegmentedButton<int>(
                    showSelectedIcon: false,
                    segments: const [
                      ButtonSegment(
                        value: 0,
                        label: Text('Không'),
                        icon: Icon(Icons.sentiment_satisfied_alt_rounded, size: 18),
                      ),
                      ButtonSegment(
                        value: 1,
                        label: Text('Ít'),
                        icon: Icon(Icons.sentiment_neutral_rounded, size: 18),
                      ),
                      ButtonSegment(
                        value: 2,
                        label: Text('Vừa'),
                        icon: Icon(Icons.sentiment_dissatisfied_rounded, size: 18),
                      ),
                      ButtonSegment(
                        value: 3,
                        label: Text('Nhiều'),
                        icon: Icon(Icons.mood_bad_rounded, size: 18),
                      ),
                    ],
                    selected: {answers[index]},
                    onSelectionChanged: (value) => onAnswerChanged(index, value.first),
                  ),
                ),
              ],
            ),
          ),
        );
      }),
    );
  }
}