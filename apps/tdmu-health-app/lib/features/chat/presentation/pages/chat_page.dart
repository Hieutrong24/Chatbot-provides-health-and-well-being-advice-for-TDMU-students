import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_loading.dart';
import '../../domain/entities/chat_message_entity.dart';
import '../controllers/chat_controller.dart';
import '../widgets/chat_input.dart';
import '../widgets/citation_list.dart';
import '../widgets/crisis_alert_card.dart';
import '../widgets/message_bubble.dart';

class ChatPage extends ConsumerStatefulWidget {
  const ChatPage({super.key});

  @override
  ConsumerState<ChatPage> createState() => _ChatPageState();
}

class _ChatPageState extends ConsumerState<ChatPage> {
  final TextEditingController _controller = TextEditingController();

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final state = ref.watch(chatControllerProvider);

    return Scaffold(
      backgroundColor: const Color(0xFFF8F4FB),
      appBar: AppBar(
        elevation: 0,
        backgroundColor: const Color(0xFFF8F4FB),
        surfaceTintColor: Colors.transparent,
        titleSpacing: 16,
        title: Row(
          children: [
            Container(
              width: 42,
              height: 42,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(14),
                gradient: const LinearGradient(
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                  colors: [
                    Color(0xFF5B3F98),
                    Color(0xFF9B6DCE),
                    Color(0xFFE59ACF),
                  ],
                ),
                boxShadow: const [
                  BoxShadow(
                    color: Color(0x255B3F98),
                    blurRadius: 18,
                    offset: Offset(0, 8),
                  ),
                ],
              ),
              child: const Icon(
                Icons.favorite_rounded,
                color: Colors.white,
                size: 20,
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'Trò chuyện hỗ trợ',
                    style: theme.textTheme.titleLarge?.copyWith(
                      fontWeight: FontWeight.w800,
                      color: const Color(0xFF2E204D),
                      letterSpacing: 0.1,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    'Không gian dịu nhẹ để bạn chia sẻ',
                    style: theme.textTheme.bodySmall?.copyWith(
                      color: const Color(0xFF8B7AA6),
                      fontWeight: FontWeight.w500,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [
              Color(0xFFF8F4FB),
              Color(0xFFFDF7FB),
              Color(0xFFF6F0FA),
              Color(0xFFF9F5FF),
            ],
            stops: [0.0, 0.3, 0.7, 1.0],
          ),
        ),
        child: Column(
          children: [
            Expanded(
              child: state.when(
                data: (messages) => ListView.builder(
                  padding: const EdgeInsets.fromLTRB(16, 14, 16, 10),
                  itemCount: messages.length,
                  itemBuilder: (_, index) => _ChatMessageSection(
                    message: messages[index],
                    onOpenEmergency: () => context.push(RouteNames.emergency),
                  ),
                ),
                error: (err, _) => Center(
                  child: Container(
                    margin: const EdgeInsets.all(20),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 18,
                      vertical: 16,
                    ),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(22),
                      color: Colors.white.withOpacity(0.9),
                      border: Border.all(
                        color: const Color(0xFFF0C7D7),
                      ),
                      boxShadow: const [
                        BoxShadow(
                          color: Color(0x14A24E72),
                          blurRadius: 20,
                          offset: Offset(0, 10),
                        ),
                      ],
                    ),
                    child: Text(
                      '$err',
                      style: theme.textTheme.bodyMedium?.copyWith(
                        color: const Color(0xFF9A4E72),
                        fontWeight: FontWeight.w600,
                      ),
                      textAlign: TextAlign.center,
                    ),
                  ),
                ),
                loading: () => const AppLoading(),
              ),
            ),
            SafeArea(
              top: false,
              child: Container(
                padding: const EdgeInsets.fromLTRB(16, 10, 16, 18),
                decoration: BoxDecoration(
                  color: Colors.white.withOpacity(0.72),
                  border: Border(
                    top: BorderSide(
                      color: const Color(0xFFE9DDF3).withOpacity(0.95),
                    ),
                  ),
                  boxShadow: const [
                    BoxShadow(
                      color: Color(0x12000000),
                      blurRadius: 28,
                      offset: Offset(0, -10),
                    ),
                  ],
                ),
                child: ChatInput(
                  controller: _controller,
                  onSend: () async {
                    final text = _controller.text.trim();
                    if (text.isEmpty) return;
                    _controller.clear();
                    await ref.read(chatControllerProvider.notifier).send(text);
                  },
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _ChatMessageSection extends StatelessWidget {
  const _ChatMessageSection({
    required this.message,
    required this.onOpenEmergency,
  });

  final ChatMessageEntity message;
  final VoidCallback onOpenEmergency;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        MessageBubble(message: message),
        if (!message.isUser && message.citations.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(left: 8, right: 8, bottom: 8),
            child: CitationList(items: message.citations),
          ),
        if (message.isCrisis)
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 8),
            child: CrisisAlertCard(onOpenEmergency: onOpenEmergency),
          ),
      ],
    );
  }
}