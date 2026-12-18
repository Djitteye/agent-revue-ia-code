import java.sql.Connection;
import java.sql.Statement;

public class UserService {
    public void deleteUser(Connection conn, String userId) throws Exception {
        Statement stmt = conn.createStatement();
        // Faille : Injection SQL via Statement au lieu de PreparedStatement
        String sql = "DELETE FROM accounts WHERE id = " + userId;
        stmt.executeUpdate(sql);
    }
}
