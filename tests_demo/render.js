function afficherCommentaire(commentaireUtilisateur) {
    const container = document.getElementById("comments");
    // Faille : Insertion directe de HTML non nettoyé (Cross-Site Scripting)
    container.innerHTML = "<div class='comment'>" + commentaireUtilisateur + "</div>";
}
