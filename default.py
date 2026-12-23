# -*- coding: UTF-8 -*-
# /*
# *
# *  This Program is free software; you can redistribute it and/or modify
# *  it under the terms of the GNU General Public License as published by
# *  the Free Software Foundation; either version 2, or (at your option)
# *  any later version.
# *
# *  This Program is distributed in the hope that it will be useful,
# *  but WITHOUT ANY WARRANTY; without even the implied warranty of
# *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# *  GNU General Public License for more details.
# *
# *  You should have received a copy of the GNU General Public License
# *  along with this program; see the file COPYING.  If not, write to
# *  the Free Software Foundation, 675 Mass Ave, Cambridge, MA 02139, USA.
# *  http://www.gnu.org/copyleft/gpl.html
# *
# */
import os
import sys
import xbmc
import xbmcaddon
import xbmcgui
import xbmcplugin
import util
import xbmcvfs
import xbmcprovider
import xbmcutil
import resolver

__scriptid__ = 'plugin.video.ceknito.sk'
__scriptname__ = 'ceknito.sk'
__addon__ = xbmcaddon.Addon(id=__scriptid__)
__language__ = __addon__.getLocalizedString
__settings__ = __addon__.getSetting

sys.path.append(os.path.join(__addon__.getAddonInfo('path'), 'resources', 'lib'))
import ceknito
settings = {'downloads': __addon__.getSetting('downloads'), 'quality': __addon__.getSetting('quality'),
            'keep-searches': __addon__.getSetting('keep-searches')}


class CeknitoXBMCContentProvider(xbmcprovider.XBMCMultiResolverContentProvider):
    def play(self, item):
        stream = self.resolve(item['url'])
        if not stream:
            xbmcplugin.setResolvedUrl(int(sys.argv[1]), False, xbmcgui.ListItem())
            return
        xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, xbmcgui.ListItem(path=stream['url']))

    def do_search(self, what):
        if what in ('', '#'):
            what = xbmcgui.Dialog().input(xbmcutil.__lang__(30003)).strip()
            if not what:
                # canceled, do not save it to the search history
                xbmcplugin.endOfDirectory(int(sys.argv[1]), False)
                return
        xbmcprovider.XBMCMultiResolverContentProvider.do_search(self, what)

xbmcplugin.setContent(int(sys.argv[1]), 'movies')

params = util.params()
CeknitoXBMCContentProvider(ceknito.CeknitoContentProvider(tmp_dir=xbmcvfs.translatePath(__addon__.getAddonInfo('profile'))), settings, __addon__).run(params)
