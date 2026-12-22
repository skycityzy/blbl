package blbl.cat3399.core.update

import org.junit.Assert.assertEquals
import org.junit.Test

class ReleaseAssetsTest {
    @Test
    fun releaseVersionUsesOwnedVersionedAsset() {
        assertEquals(
            "https://github.com/skycityzy/blbl/releases/download/v0.1.30/blbl-0.1.30-release.apk",
            ReleaseAssets.apkUrl("v0.1.30", debug = false),
        )
    }

    @Test
    fun checksumSelectsExactFileAndAcceptsSha256sumBinaryMarker() {
        val desired = "A".repeat(64)
        val other = "b".repeat(64)
        val manifest = "$other  blbl-0.1.3-release.apk\n$desired *blbl-0.1.30-release.apk\n"
        assertEquals(desired.lowercase(), ReleaseAssets.expectedSha256(manifest, "blbl-0.1.30-release.apk"))
    }

    @Test(expected = IllegalArgumentException::class)
    fun missingAssetIsRejected() {
        ReleaseAssets.expectedSha256("a".repeat(64) + "  another.apk", "wanted.apk")
    }

    @Test(expected = IllegalArgumentException::class)
    fun duplicateAssetIsRejected() {
        val entry = "a".repeat(64) + "  wanted.apk"
        ReleaseAssets.expectedSha256("$entry\n$entry", "wanted.apk")
    }

    @Test(expected = IllegalArgumentException::class)
    fun unrelatedDownloadOriginIsRejected() {
        ReleaseAssets.checksumUrl("https://example.com/another.apk")
    }

    @Test(expected = IllegalArgumentException::class)
    fun versionCannotInjectAPath() {
        ReleaseAssets.apkUrl("0.1.30/../another", debug = false)
    }
}
