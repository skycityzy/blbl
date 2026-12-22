package blbl.cat3399.core.update

/** Public release layout and the standard sha256sum manifest used by our updater. */
internal object ReleaseAssets {
    const val BASE_URL = "https://github.com/skycityzy/blbl/releases"
    const val CHANGELOG_URL = "$BASE_URL/latest/download/CHANGELOG.md"

    fun latestApkUrl(debug: Boolean): String {
        val channel = if (debug) "debug" else "release"
        return "$BASE_URL/latest/download/blbl-latest-$channel.apk"
    }

    fun apkUrl(versionName: String, debug: Boolean): String {
        val version = versionName.trim().removePrefix("v")
        require(Regex("[0-9]+(?:\\.[0-9]+){2}").matches(version)) { "无效的发布版本" }
        val channel = if (debug) "debug" else "release"
        return "$BASE_URL/download/v$version/blbl-$version-$channel.apk"
    }

    fun checksumUrl(apkUrl: String): String {
        require(apkUrl.startsWith("$BASE_URL/download/") || apkUrl.startsWith("$BASE_URL/latest/download/")) {
            "更新来源不是 skycityzy/blbl"
        }
        require(apkUrl.endsWith(".apk") && !apkUrl.contains("?") && !apkUrl.contains("#") && !apkUrl.contains("/../")) {
            "无效的安装包地址"
        }
        return apkUrl.substringBeforeLast("/") + "/SHA256SUMS"
    }

    fun expectedSha256(manifest: String, fileName: String): String {
        val matches =
            manifest.lineSequence().mapNotNull { raw ->
                val match = Regex("^([0-9a-fA-F]{64})[ \\t]+\\*?([^\\r\\n]+)$").matchEntire(raw.trim())
                    ?: return@mapNotNull null
                if (match.groupValues[2] == fileName) match.groupValues[1].lowercase() else null
            }.toList()
        require(matches.size == 1) { "安装包校验清单缺失或不唯一" }
        return matches.single()
    }
}
