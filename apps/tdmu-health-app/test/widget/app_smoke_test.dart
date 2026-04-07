import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:tdmu_health_app/core/widgets/app_button.dart';

void main() {
  testWidgets('app button renders', (tester) async {
    await tester.pumpWidget(
      const MaterialApp(
        home: Scaffold(
          body: AppButton(label: 'Test'),
        ),
      ),
    );
    expect(find.text('Test'), findsOneWidget);
  });
}
