import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/chat_message_entity.dart';
import '../../domain/repositories/chat_repository.dart';

final chatControllerProvider = StateNotifierProvider<ChatController, AsyncValue<List<ChatMessageEntity>>>(
  (ref) => ChatController(sl<ChatRepository>())..load(),
);

class ChatController extends StateNotifier<AsyncValue<List<ChatMessageEntity>>> {
  ChatController(this.repository) : super(const AsyncValue.loading());

  final ChatRepository repository;

  Future<void> load() async {
    state = const AsyncValue.loading();
    state = AsyncValue.data(await repository.getHistory());
  }

  Future<void> send(String text) async {
    final current = state.value ?? [];
    final optimistic = [...current, ChatMessageEntity(id: 'tmp', text: text, isUser: true)];
    state = AsyncValue.data(optimistic);
    final reply = await repository.sendMessage(text);
    final history = await repository.getHistory();
    state = AsyncValue.data(history);
    if (reply.isCrisis) {
      state = AsyncValue.data(history);
    }
  }
}
