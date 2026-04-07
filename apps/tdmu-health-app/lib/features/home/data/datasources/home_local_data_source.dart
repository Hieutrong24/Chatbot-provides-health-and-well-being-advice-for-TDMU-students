import '../models/home_dashboard_model.dart';

class HomeLocalDataSource {
  HomeDashboardModel getFallbackDashboard() => HomeDashboardModel.fallback();
}
